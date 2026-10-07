#!/usr/bin/env python3
"""Offline self-check: fake docs site, run sync/build, assert change detection. Run: python3 tests/selfcheck.py"""
import http.server, json, os, shutil, subprocess, sys, tempfile, threading

tmp = tempfile.mkdtemp()
os.environ.update(DVS_ROOT=tmp, DVS_CONFIG=f"{tmp}/sources.json", DVS_DELAY="0", DVS_RETRY="0")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import sync  # noqa: E402

SITE = {}
FAIL = set()


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in FAIL:
            self.send_response(500); self.end_headers(); return
        body = SITE.get(self.path)
        if body is None:
            self.send_response(404); self.end_headers(); return
        self.send_response(200); self.end_headers(); self.wfile.write(body.encode())

    def log_message(self, *a):
        pass


srv = http.server.HTTPServer(("127.0.0.1", 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"

big = "# Big\n\nintro\n\n" + "".join(f"## Sec {i}\n\n" + "text " * 150 + "\n\n```py\nprint(1)\n```\n\n" for i in range(8))
SITE.update({
    "/a.md": "---\ntitle: Page A\n---\nAlpha body text that is long enough to keep.\n",
    "/guide/b.md": "> Documentation Index\n> see /llms.txt\n\n# Page B\n\nBeta body text that is long enough to keep.\n",
    "/guide/c.md": big,
})


def index():
    return "# Site\n" + "\n".join(f"- [{p}]({base}{p})" for p in SITE if p != "/llms.txt")


SITE["/llms.txt"] = ""
json.dump({"sources": [{"name": "fake", "type": "llms", "index": f"{base}/llms.txt", "version": "1.0", "version_label": "fake snapshot"}]},
          open(f"{tmp}/sources.json", "w"))


def cycle():
    SITE["/llms.txt"] = index()
    rep = sync.sync(False)["fake@1.0"]
    return rep, sync.build()


def vault_files():
    return {os.path.relpath(os.path.join(d, f), tmp): open(os.path.join(d, f)).read()
            for d, _, fs in os.walk(f"{tmp}/vault") for f in fs}


def validate():
    r = subprocess.run([sys.executable, os.path.join(os.path.dirname(sync.__file__), "validate.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


# 1. first run adds everything, chunks the big page, validates
rep, built = cycle()
assert sorted(rep["added"]) == ["a", "guide/b", "guide/c"], rep
assert not rep["changed"] and not rep["removed"] and not rep["errors"], rep
v1 = vault_files()
assert sum(1 for k in v1 if "fake-guide-c-" in k) > 1, "big page should split"
assert "Documentation Index" not in v1["vault/by-subject/fake/1.0/guide/fake-guide-b-1-0.md"], "index noise stripped"
assert "# Page A" in v1["vault/by-subject/fake/1.0/general/fake-a-1-0.md"], "title from frontmatter becomes H1"
validate()

# 2. no change -> nothing detected, nothing rewritten
rep, built = cycle()
assert not (rep["added"] or rep["changed"] or rep["removed"]) and not built, (rep, built)
assert vault_files() == v1

# 3. edit one page -> only it changes
SITE["/guide/b.md"] += "\nNew paragraph added to the page.\n"
rep, built = cycle()
assert rep["changed"] == ["guide/b"] and built == {"fake@1.0": 1}, (rep, built)
v3 = vault_files()
assert [k for k in v3 if v3[k] != v1.get(k) and "index" not in k] == ["vault/by-subject/fake/1.0/guide/fake-guide-b-1-0.md"]

# 4. page fails (500): kept, error reported, NOT removed
FAIL.add("/a.md")
rep, _ = cycle()
assert not rep["removed"] and rep["errors"], rep
assert "vault/by-subject/fake/1.0/general/fake-a-1-0.md" in vault_files()
FAIL.clear()

# 5. page dropped from index -> outputs deleted
del SITE["/guide/c.md"]
rep, _ = cycle()
assert rep["removed"] == ["guide/c"], rep
assert not [k for k in vault_files() if "fake-guide-c-" in k]
validate()

# 5b. full mode: vault/ and raw/ wiped (CI checkout) -> full rebuild is identical, report shows no changes, manifest untouched
before, man = vault_files(), open(f"{tmp}/state/manifest.json").read()
shutil.rmtree(f"{tmp}/vault"); shutil.rmtree(f"{tmp}/raw")
rep = sync.sync(False, full=True)["fake@1.0"]
sync.build()
assert not (rep["added"] or rep["changed"] or rep["removed"]), rep
assert vault_files() == before and open(f"{tmp}/state/manifest.json").read() == man
validate()

# 5c. case-only key rename (readme -> README): raw file of the old key is not deleted, it is the new key's file on Windows and macOS
SITE["/guide/Zed.md"] = "# Zed\n\nCase rename body text that is long enough to keep.\n"
cycle()
del SITE["/guide/Zed.md"]
SITE["/guide/zed.md"] = "# Zed\n\nCase rename body text that is long enough to keep.\n"
removed, real_rm = [], sync.rm
sync.rm = lambda p: (removed.append(p), real_rm(p))
rep, _ = cycle()
sync.rm = real_rm
assert not [r for r in removed if r.endswith("raw/fake/1.0/guide/Zed.md")], removed
del SITE["/guide/zed.md"]
cycle()
validate()

# 6. broken index (empty) -> error, nothing deleted
SITE["/llms.txt"] = ""
before = vault_files()
rep = sync.sync(False)["fake@1.0"]
assert "error" in rep and vault_files() == before, rep
# 7. oversize paragraph holding a fence is never cut mid-fence
body = "Step\n```go\n" + "x := 1\n" * 500 + "```"
assert all(t.count("```") % 2 == 0 for _, t in sync.shatter("## H", body))

# 8. sphinx html -> markdown: no inline backticks, first h1 kept, later h1 demoted
sp = sync.Sphinx()
sp.feed('<section><h1>T<a class="headerlink" href="#t">x</a></h1><p>use <code>foo</code></p>'
        '<section><h1>S</h1><div class="highlight"><pre>a = 1</pre></div></section></section>')
md = sp.text()
assert "# T" in md and "## S" in md and "`foo`" not in md and "```\na = 1" in md, md
# 9. extra H1s outside fences become H2, fenced "# comment" lines untouched
t = sync.clean("# A\n\n# B\n\n```bash\n# c\n```\n")
assert "\n# B" not in t and t.startswith("# A") and "## B" in t and "\n# c\n" in t, t
# 10. plain(): bold and inline backticks gone outside fences, kept inside; [[ ]] spans kept
t = sync.plain("a **b** `c` and `[[x]]`\n```\n**k** `v`\n```")
assert t == "a b c and `[[x]]`\n```\n**k** `v`\n```", t
# 11. plain(): multi-line bold stripped; code nested in a longer fence untouched
t = sync.plain("a **not a\nmulti** x\n\n````md\n```json\n\"b\": \"**22**\"\n```\n````\n")
assert t == "a not a\nmulti x\n\n````md\n```json\n\"b\": \"**22**\"\n```\n````\n", t
assert [i for _, i, _ in sync.fenced(["````", "```", "x", "```", "````", "y"])] == [True] * 5 + [False]
# 12. link rewriting: vault page -> root-relative path, unknown -> absolute URL, anchor -> text, fenced untouched
lm = {sync.norm("https://x.dev/guide/a"): "by-subject/s/g/s-guide-a.md"}
t = sync.rewrite_links("[a](a.md#h) [b](../nope.md) [c](#top) [m](mailto:z@x.dev)\n```\n[a](a.md)\n```", "https://x.dev/guide/index", lm)
assert t == "[a](by-subject/s/g/s-guide-a.md) [b](https://x.dev/nope.md) c [m](mailto:z@x.dev)\n```\n[a](a.md)\n```", t
# 13. strip_boilerplate: toc, footer, rules, shortcodes, JSX wrappers go; callout text, labels, tab titles stay; fences untouched
t = sync.strip_boilerplate("# T\n\n## Table of contents\n\n- [A](#a)\n- [B](#b)\n- [C](#c)\n\n***\n\n{{< history >}}\n\n- Introduced in 17.0.\n\n{{< /history >}}\n"
                           "<Note>\n  Be careful.\n</Note>\n\n<Tabs>\n  <Tab title=\"Web UI\">\n    Click save.\n  </Tab>\n</Tabs>\n"
                           "[![badge](https://img.shields.io/badge/b.svg)](https://x.dev)\n![shot](a.png) after\n```\n<Note>\n***\n- [A](#a)\n```\nThis documentation is built and hosted on [Mintlify](https://mintlify.com), a platform\n")
assert "Table of contents" not in t and "[A](#a)\n- [B]" not in t and "***\n\n" not in t.split("```")[0] and "{{" not in t and "<Tab" not in t
assert "Note:" in t and "Be careful." in t and "Web UI:" in t and "Introduced in 17.0." in t and "shot after" in t and "badge" not in t and "Mintlify" not in t
assert "```\n<Note>\n***\n- [A](#a)\n```" in t, t
assert sync.strip_boilerplate("select Create new ({{< icon name=\"x\" >}}) now\n| a | {{< yes >}} |") == "select Create new now\n| a | Yes |"
# 14. review fixes: anchor list without TOC context kept, badge dropped but content image alt kept, shortcode tab title kept
t = sync.strip_boilerplate("Supported values:\n\n- [a](#a)\n- [b](#b)\n- [c](#c)\n\n![Pipeline graph with two stages](g.png)\n[![ci](https://img.shields.io/badge/x.svg)](https://x.dev)\n{{< tab title=\"glab\" >}}\ntext\n{{< /tab >}}\n")
assert "- [a](#a)\n- [b](#b)\n- [c](#c)" in t and "Pipeline graph with two stages" in t and "shields" not in t and "glab:" in t and "{{" not in t, t
assert "[a](#a)" not in sync.strip_boilerplate("On this page:\n\n- [a](#a)\n- [b](#b)\n- [c](#c)\n\nbody")
# 15. versions are additive: same pages at a second version, no slug collision, both folders survive, subject index lists both
SITE["/llms.txt"] = index()
v1 = vault_files()
rep = sync.sync(False, only="fake", version="2.0")["fake@2.0"]
sync.build("fake", "2.0")
v2 = vault_files()
assert all(v2[k] == v1[k] for k in v1 if "/1.0/" in k), "1.0 files must be untouched"
n1 = [k for k in v2 if "/fake/1.0/" in k and not k.endswith("index.md")]
n2 = [k for k in v2 if "/fake/2.0/" in k and not k.endswith("index.md")]
assert n1 and len(n1) == len(n2), (n1, n2)
stems = [os.path.basename(k) for k in n1 + n2]
assert len(stems) == len(set(stems)), "slug collision across versions"
assert all(os.path.basename(k)[:-3].endswith("-2-0") for k in n2) and 'tags: ["fake", "fake-2.0"]' in v2[n2[0]]
assert "[1.0]" in v2["vault/by-subject/fake/index.md"] and "[2.0]" in v2["vault/by-subject/fake/index.md"]
assert set(json.load(open(f"{tmp}/state/manifest.json"))["sources"]) == {"fake@1.0", "fake@2.0"}
validate()
# 16. no version, no run
json.dump({"sources": [{"name": "x", "type": "llms", "index": "u", "version_label": "x"}]}, open(f"{tmp}/sources.json", "w"))
try:
    sync.sync(True)
    raise AssertionError("ran without a version")
except SystemExit as e:
    assert "version required" in str(e)
print("selfcheck OK")
