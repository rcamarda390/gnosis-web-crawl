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
json.dump({"sources": [{"name": "fake", "type": "llms", "index": f"{base}/llms.txt", "version_label": "fake snapshot"}]},
          open(f"{tmp}/sources.json", "w"))


def cycle():
    SITE["/llms.txt"] = index()
    rep = sync.sync(False)["fake"]
    return rep, sync.build()


def vault_files():
    return {os.path.relpath(os.path.join(d, f), tmp): open(os.path.join(d, f)).read()
            for d, _, fs in os.walk(f"{tmp}/library") for f in fs}


def validate():
    """library -> build/_all (every subject as one vault) -> validate.py"""
    here = os.path.dirname(sync.__file__)
    for s in ("build_vault.py", "validate.py"):
        r = subprocess.run([sys.executable, os.path.join(here, s)] + (["_all", "--commit", "test"] if s == "build_vault.py" else []),
                           capture_output=True, text=True)
        assert r.returncode == 0, s + "\n" + r.stdout + r.stderr


# 1. first run adds everything, chunks the big page, validates
rep, built = cycle()
assert sorted(rep["added"]) == ["a", "guide/b", "guide/c"], rep
assert not rep["changed"] and not rep["removed"] and not rep["errors"], rep
v1 = vault_files()
assert sum(1 for k in v1 if "fake-guide-c" in k) > 1, "big page should split"
assert "Documentation Index" not in v1["library/fake/guide/fake-guide-b.md"], "index noise stripped"
assert "# Page A" in v1["library/fake/general/fake-a.md"], "title from frontmatter becomes H1"
validate()

# 2. no change -> nothing detected, nothing rewritten
rep, built = cycle()
assert not (rep["added"] or rep["changed"] or rep["removed"]) and not built, (rep, built)
assert vault_files() == v1

# 3. edit one page -> only it changes
SITE["/guide/b.md"] += "\nNew paragraph added to the page.\n"
rep, built = cycle()
assert rep["changed"] == ["guide/b"] and built == {"fake": 1}, (rep, built)
v3 = vault_files()
assert [k for k in v3 if v3[k] != v1.get(k) and "index" not in k] == ["library/fake/guide/fake-guide-b.md"]

# 4. page fails (500): kept, error reported, NOT removed
FAIL.add("/a.md")
rep, _ = cycle()
assert not rep["removed"] and rep["errors"], rep
assert "library/fake/general/fake-a.md" in vault_files()
FAIL.clear()

# 5. page dropped from index -> outputs deleted
del SITE["/guide/c.md"]
rep, _ = cycle()
assert rep["removed"] == ["guide/c"], rep
assert not [k for k in vault_files() if "fake-guide-c" in k]
validate()

# 5a. removed page with an inbound link from an UNCHANGED page: incremental run points the link at the source URL
SITE["/x.md"] = "# X\n\nX links to [see y](y.md) and has enough body text to keep.\n"
SITE["/y.md"] = "# Y\n\nY is the target page and has enough body text to keep.\n"
cycle()
assert "(by-subject/fake/general/fake-y.md)" in vault_files()["library/fake/general/fake-x.md"]
del SITE["/y.md"]
rep, _ = cycle()
assert rep["removed"] == ["y"] and not rep["changed"], rep
assert f"[see y]({base}/y.md)" in vault_files()["library/fake/general/fake-x.md"], vault_files()["library/fake/general/fake-x.md"]
assert "dead" not in json.load(open(f"{tmp}/state/manifest.json")), "dead-link map consumed by build"
# 5a0. the page comes back: the UNCHANGED page's absolute link points at the vault path again
SITE["/y.md"] = "# Y\n\nY is back as the target page and has enough body text to keep.\n"
rep, _ = cycle()
assert rep["added"] == ["y"] and not rep["changed"], rep
assert "[see y](by-subject/fake/general/fake-y.md)" in vault_files()["library/fake/general/fake-x.md"], vault_files()["library/fake/general/fake-x.md"]
del SITE["/y.md"]
cycle()
validate()
del SITE["/x.md"]
cycle()

# 5a1. a "dead" path that exists again (case-only rename, slug collision) stays a live link
live = "library/fake/guide/fake-guide-b.md"
assert os.path.exists(f"{tmp}/{live}")
write_to = f"{tmp}/library/fake/general/fake-a.md"
orig = open(write_to).read()
open(write_to, "a").write("\nSee [b](by-subject/fake/guide/fake-guide-b.md).\n")
sync.fix_dead_links({"by-subject/fake/guide/fake-guide-b.md": "https://gone.example/b"})
assert "(by-subject/fake/guide/fake-guide-b.md)" in open(write_to).read()
open(write_to, "w").write(orig)

# 5a2. _subject.json: metadata beside the subject, dates set, never shipped in a vault
meta = json.load(open(f"{tmp}/library/fake/_subject.json"))
assert meta["capture"] == "crawled" and meta["last_checked"] == sync.TODAY and meta["files"] > 0, meta
assert not [f for d, _, fs in os.walk(f"{tmp}/build/_all") for f in fs if not f.endswith(".md")]

# 5b. full mode: library/ and raw/ wiped -> full rebuild is identical, report shows no changes, manifest untouched
before, man = vault_files(), open(f"{tmp}/state/manifest.json").read()
shutil.rmtree(f"{tmp}/library"); shutil.rmtree(f"{tmp}/raw")
rep = sync.sync(False, full=True)["fake"]
sync.build()
assert not (rep["added"] or rep["changed"] or rep["removed"]), rep
assert vault_files() == before and open(f"{tmp}/state/manifest.json").read() == man
validate()

# 5b2. library folder missing, incremental run (no --full): source is refilled, not left empty
shutil.rmtree(f"{tmp}/library"); shutil.rmtree(f"{tmp}/raw")
rep = sync.sync(False)["fake"]
sync.build()
assert not (rep["added"] or rep["changed"] or rep["removed"]), rep
assert vault_files() == before

# 5c. case-only key rename (readme -> README): raw file of the old key is not deleted, it is the new key's file on Windows and macOS
SITE["/guide/Zed.md"] = "# Zed\n\nCase rename body text that is long enough to keep.\n"
cycle()
del SITE["/guide/Zed.md"]
SITE["/guide/zed.md"] = "# Zed\n\nCase rename body text that is long enough to keep.\n"
removed, real_rm = [], sync.rm
sync.rm = lambda p: (removed.append(p), real_rm(p))
rep, _ = cycle()
sync.rm = real_rm
assert not [r for r in removed if r.endswith("raw/fake/guide/Zed.md")], removed
del SITE["/guide/zed.md"]
cycle()
validate()

# 6. broken index (empty) -> error, nothing deleted
SITE["/llms.txt"] = ""
before = vault_files()
rep = sync.sync(False)["fake"]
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
# 8b. <pre> holding its own ``` fences (airflow doc_md docstring) gets a longer outer fence; later "# comment" stays code
sp = sync.Sphinx()
sp.feed('<section><h1>T</h1><pre>t1.doc_md = """\n#### Doc\n```bash\ndate\n```\n"""</pre><p>mid</p><pre># c\nx = 1</pre></section>')
md = sync.clean(sp.text())
assert "````\nt1.doc_md" in md and "\n```bash\ndate\n```\n" in md, md
assert [o for *_, o in sync.fenced(md.split("\n"))][-1:] == [False] and "\n# c\n" in md and "## c" not in md, md
for h, b in sync.split_fence(md, __import__("re").compile(r"^## ")):
    assert [o for *_, o in sync.fenced(b.split("\n"))][-1:] in ([], [False]), b
# 8c. sphinx page that 404s (moved upstream) is reported as 404, not as a parse failure
_, pages, errs = sync.fetch_sphinx({"pages": [f"{base}/gone.html"], "version_label": "x"}, None)
assert not pages and len(errs) == 1 and "404 not found" in errs[0][1], errs
# 9. extra H1s outside fences become H2, fenced "# comment" lines untouched
t = sync.clean("# A\n\n# B\n\n```bash\n# c\n```\n")
assert "\n# B" not in t and t.startswith("# A") and "## B" in t and "\n# c\n" in t, t
# 9b. sphinx drops text before the first H1 only outside fences (git man pages have no H1, "# comment" lives in a code block)
assert sync.drop_before_h1("[ aws ]\n\n# T\nx") == "# T\nx"
t = "## NAME\n\n```\n# c\n```\n"
assert sync.drop_before_h1(t) == t
# 9c. commented-out fence does not leave an unclosed fence; comment inside a fence is kept
t = sync.clean("# A\n\n<!--\n```\n#%%\n``` -->\n\ntext\n\n```html\n<!-- keep -->\n```\n")
assert "#%%" not in t and "<!-- keep -->" in t and [o for *_, o in sync.fenced(t.split("\n"))][-1:] == [False], t
# 9f. ** inside a code span does not pair with a later bold marker, and the span is kept (bare ** reads as bold)
assert sync.plain("| **A** | for example `j****.com`. |\n| **B** | x |") == "| A | for example `j****.com`. |\n| B | x |"
# 9e. Mintlify agent: front matter, blank line, then the llms.txt blockquote: blockquote dropped, page H1 kept
t = sync.clean("---\nagent:\n  method: GET\n---\n\n> ## Documentation Index\n> Fetch: https://x/llms.txt\n\n# Real\n\nbody\n")
assert t.startswith("# Real\n") and "Documentation Index" not in t, t
# 9d. literal [[x]] outside code spans is spaced apart, inside spans kept
assert sync.plain("<code>[[a, [b]]]</code> `[[k]]`") == "<code>[ [a, [b] ]]</code> `[[k]]`"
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
assert sync.norm("https://www.x.dev/guide/a.md") == sync.norm("https://x.dev/guide/a")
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
# 15. source page with an unclosed fence gets it closed (same marker); balanced pages unchanged
closed = sync.close_fence("## A\n\n```bash\nx = 1\n\n## still code\n")
assert [o for *_, o in sync.fenced(closed.split("\n"))][-1:] == [False] and closed.endswith("```\n"), closed
assert sync.close_fence("a\n```\nb\n```\n") == "a\n```\nb\n```\n"
assert sync.close_fence("````md\n```\nx\n") .endswith("````\n")
# 16. llms follow_links: every level, same site only (www or not), assets and other hosts skipped,
#     HTML-only pages converted, a discovered dead link is not an error, max_pages caps the crawl
site = {"https://www.x.dev/llms.txt": "- [A](https://www.x.dev/docs/a.md)",
        "https://www.x.dev/docs/a.md": "[b](https://x.dev/docs/b) [img](/logo.png) [o](https://other.dev/c) [a](#top)",
        "https://www.x.dev/docs/b.md": "[z](/vs/z) [dead](/dead) [a again](https://www.x.dev/docs/a) [h](https://x.dev/docs/a\\#h)",
        "https://www.x.dev/vs/z.md": "<!doctype html><html></html>"}
html = {"https://www.x.dev/vs/z": "# Z\n[root](https://x.dev/)", "https://www.x.dev/": "# Home"}
saved = sync.get, sync.page_markdown, sync.DELAY
sync.get, sync.page_markdown, sync.DELAY = site.get, lambda u: (html.get(u), None), 0
src = {"index": "https://www.x.dev/llms.txt", "follow_links": True, "html_pages": True, "version_label": "v"}
_, pages, errs = sync.fetch_llms(src, {})
assert sorted(pages) == ["docs/a", "docs/b", "index", "vs/z"] and errs == [], (sorted(pages), errs)
assert pages["docs/b"][0] == "https://www.x.dev/docs/b", pages["docs/b"][0]
_, pages, errs = sync.fetch_llms({**src, "max_pages": 2}, {})
assert sorted(pages) == ["docs/a", "docs/b"] and len(errs) == 1 and "max_pages 2" in errs[0][1], (sorted(pages), errs)
_, pages, errs = sync.fetch_llms({k: v for k, v in src.items() if k != "follow_links"}, {})
assert sorted(pages) == ["docs/a"] and errs == [], (sorted(pages), errs)
sync.get, sync.page_markdown, sync.DELAY = saved
# 17. follow_links data safety: a failed hub page hides its links, so its unreached children are not removed;
#     once the hub fetches again, a link the hub really dropped is removed
SITE.update({"/crawl.txt": f"- [hub]({base}/hub.md)", "/hub.md": f"# Hub\n\nHub body long enough. [leaf]({base}/leaf.md)\n",
             "/leaf.md": "# Leaf\n\nLeaf body text that is long enough to keep.\n"})
json.dump({"sources": [{"name": "crawl", "type": "llms", "index": f"{base}/crawl.txt", "follow_links": True,
                        "version_label": "crawl snapshot"}]}, open(f"{tmp}/sources.json", "w"))
rep = sync.sync(False, "crawl")["crawl"]
assert sorted(rep["added"]) == ["hub", "leaf"] and not rep["errors"], rep
FAIL.add("/hub.md")
rep = sync.sync(False, "crawl")["crawl"]
assert rep["errors"] and rep["removed"] == [] and os.path.exists(f"{tmp}/raw/crawl/leaf.md"), rep
FAIL.discard("/hub.md")
SITE["/hub.md"] = "# Hub\n\nHub body long enough, leaf link gone.\n"
rep = sync.sync(False, "crawl")["crawl"]
assert rep["removed"] == ["leaf"] and not rep["errors"], rep
# 18. openapi: one page per tag (+ "other" for untagged, + overview), $ref resolved, a cycle stops, 2-tag operation on
#     both pages, error bodies name their schema and are expanded once on the overview, output is deterministic
spec = {"openapi": "3.1.0", "info": {"title": "T API", "version": "9.9", "description": "## Intro\nhi"},
        "tags": [{"name": "Zeta Ops", "description": "z ops"}, {"name": "Alpha"}],
        "components": {"schemas": {
            "Node": {"type": "object", "required": ["id"], "properties": {
                "id": {"type": "string", "description": "node id"}, "kind": {"enum": ["a", "b"]},
                "child": {"$ref": "#/components/schemas/Node"}}},
            "Err": {"type": "object", "properties": {"msg": {"type": "string"}}}}},
        "paths": {"/n/{id}": {"parameters": [{"name": "id", "in": "path", "required": True, "schema": {"type": "string"}}],
                              "get": {"tags": ["Alpha"], "summary": "get node", "responses": {
                                  "200": {"description": "ok", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Node"}}}},
                                  "404": {"description": "gone", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/Err"}}}},
                                  "500": {"description": "boom", "content": {"application/json": {"schema": {
                                      "type": "object", "properties": {"failure_reason": {"type": "string"}}}}}}}},
                              "post": {"tags": ["Alpha", "Zeta Ops"], "requestBody": {"content": {"application/json": {
                                  "schema": {"$ref": "#/components/schemas/Node"}, "example": {"id": "x"}}}}, "responses": {}}},
                  "/u": {"delete": {"responses": {"204": {"description": "done"}}}}}}
saved = sync.get
sync.get = lambda u: json.dumps(spec)
meta, pages, errs = sync.fetch_openapi({"spec": "https://x.dev/o.json", "version_label": "t"}, {})
sync.get = saved
assert sorted(pages) == ["alpha", "other", "overview", "zeta-ops"] and errs == [] and meta["version"].startswith("t 9.9 "), (sorted(pages), meta)
a = pages["alpha"][1]
assert a.count("\n# ") == 0 and a.startswith("# Alpha\n") and "\n## GET /n/{id}\n" in a and "\n## POST /n/{id}\n" in a, a
assert "\n## POST /n/{id}\n" in pages["zeta-ops"][1] and "z ops" in pages["zeta-ops"][1] and "\n## DELETE /u\n" in pages["other"][1]
assert "| id | path | yes | string |" in a and "- id: string, required. node id" in a and "- kind: string. One of: a, b" in a, a
assert "(recursive: Node)" in a and "Response 404: gone. Schema: Err" in a and "- msg" not in a, a
assert "Response 500: boom\n" in a and "- failure_reason: string" in a, a  # inline error schema rendered in place
assert '```json\n{\n  "id": "x"\n}\n```' in a, a
o = pages["overview"][1]
assert o.startswith("# T API overview") and "\nIntro\nhi" in o and "### Err" in o and "- msg: string" in o, o
assert sync.OpenAPI(spec).pages() == sync.OpenAPI(json.loads(json.dumps(spec))).pages()
print("selfcheck OK")
