#!/usr/bin/env python3
"""Offline check of build_vault.py and configure.py recipe edits. Run: python3 tests/vaultcheck.py"""
import json, os, re, subprocess, sys, tempfile, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "scripts")
tmp = tempfile.mkdtemp()
os.environ.update(DVS_ROOT=tmp, DVS_CONFIG=f"{tmp}/sources.json")
sys.path.insert(0, SCRIPTS)
import sync  # noqa: E402


def write(rel, text):
    p = f"{tmp}/{rel}"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)


def page(subject, slug, body, rel=()):
    t = f"{subject} {slug}"
    url = f"https://{subject}.dev/{slug}"
    return url, (sync.fm(t, "general", [subject], url, "v1", f"Use {t}.", list(rel)) + f"# {t}\n\n"
                 f"> Source: {url} · Verified against: v1 · Last reviewed: {sync.TODAY} · Task: Use {t}.\n\n{body}\n")


def run(script, *args, env=None):
    return subprocess.run([sys.executable, os.path.join(SCRIPTS, script), *args], capture_output=True, text=True,
                          env={**os.environ, **(env or {})})


# fixture library: alpha links to beta (kept) and gamma (excluded from the recipe), with relates_to to gamma
man = {"sources": {}}
pages = {
    "alpha": ("a", "Alpha links [to beta](by-subject/beta/general/beta-b.md) and [to gamma](by-subject/gamma/general/gamma-g.md#sec).\n\n"
                   "```\n[fenced](by-subject/gamma/general/gamma-g.md)\n```", ["by-subject/gamma/general/gamma-g.md"]),
    "beta": ("b", "Beta body text long enough for gnosis to keep it.", []),
    "gamma": ("g", "Gamma body text long enough for gnosis to keep it.", []),
}
for s, (slug, body, rel) in pages.items():
    url, text = page(s, slug, body, rel)
    write(f"library/{s}/general/{s}-{slug}.md", text)
    write(f"library/{s}/index.md", sync.fm(f"{s} index", s, [s, "index"], url, "v1", "Find.", []) + f"# {s} index\n\n- [{s}](by-subject/{s}/general/{s}-{slug}.md)\n")
    write(f"library/{s}/_subject.json", json.dumps({"name": s, "source_version": "v1"}))
    man["sources"][s] = {"pages": {slug: {"url": url, "outputs": [{"path": f"{s}/general/{s}-{slug}.md", "title": s}]}}}
write("library/alpha/notes.txt", "a text file that must never ship in a vault, gnosis would ingest it")
write("state/manifest.json", json.dumps(man))
write("gnosis-vaults/work/recipe.md", "# work\n\nPurpose: test.\n\n## Subjects\n\n- alpha\n- beta\n\n## Notes\n\n- gamma\n")
write("gnosis-vaults/home/recipe.md", "# home\n\n## Subjects\n\n- all\n")
write("gnosis-vaults/bad/recipe.md", "# bad\n\n## Subjects\n\n- alpha\n- nosuch\n")
write("sources.json", json.dumps({"sources": [{"name": s, "type": "llms", "index": f"https://{s}.dev/llms.txt"} for s in pages]}))

# 1. build work vault: only alpha + beta, gamma links externalized, fenced link untouched, relates_to to gamma dropped
r = run("build_vault.py", "work", "--version", "2026.11.25.3", "--commit", "abc123")
assert r.returncode == 0, r.stdout + r.stderr
out = f"{tmp}/build"
assert sorted(os.listdir(f"{out}/work/by-subject")) == ["alpha", "beta"]
a = open(f"{out}/work/by-subject/alpha/general/alpha-a.md").read()
assert "[to beta](by-subject/beta/general/beta-b.md)" in a, a
assert "[to gamma](https://gamma.dev/g)" in a, a
assert "[fenced](by-subject/gamma/general/gamma-g.md)" in a, "links inside code fences are untouched"
assert "by-subject/gamma" not in a.split("\n---\n")[0], "relates_to entry outside the vault dropped"

# 2. zip: named by vault + version, index.md and by-subject/ at the root, .md only, no _ files
z = f"{out}/gnosis-vault-work-2026.11.25.3.zip"
names = zipfile.ZipFile(z).namelist()
assert "index.md" in names and all(n == "index.md" or n.startswith("by-subject/") for n in names), names
assert all(n.endswith(".md") and not os.path.basename(n).startswith("_") for n in names), names
idx = zipfile.ZipFile(z).read("index.md").decode()
assert "Vault: work · Version: 2026.11.25.3 · Built from: abc123" in idx and "- [alpha](by-subject/alpha/index.md)" in idx, idx
assert "gamma" not in idx
rep = open(f"{out}/work.report.md").read()
assert "Links to subjects outside this vault turned into URLs: 1" in rep and "gnosis-vault-work-2026.11.25.3.zip" in rep, rep

# 3. built vault passes validate.py
r = run("validate.py", env={"DVS_VAULT": f"{out}/work"})
assert r.returncode == 0, r.stdout

# 4. "all" recipe takes every subject; _all builds without a zip
assert run("build_vault.py", "home").returncode == 0 and sorted(os.listdir(f"{out}/home/by-subject")) == ["alpha", "beta", "gamma"]
assert re.search(r"gnosis-vault-home-\d{4}\.\d\d\.\d\d\.0\.zip", " ".join(os.listdir(out))), "local build version ends in .0"
assert run("build_vault.py", "_all").returncode == 0 and not [f for f in os.listdir(out) if f.startswith("gnosis-vault-_all")]

# 4b. empty library: "all" recipe and _all fail instead of producing an index-only vault
empty = tempfile.mkdtemp()
os.makedirs(f"{empty}/gnosis-vaults/home"); open(f"{empty}/gnosis-vaults/home/recipe.md", "w").write("# home\n\n## Subjects\n\n- all\n")
for v in ("home", "_all"):
    r = run("build_vault.py", v, env={"DVS_ROOT": empty})
    assert r.returncode != 0 and "no subjects" in r.stderr, r.stderr

# 5. errors: unknown subject, missing recipe, bad version
assert run("build_vault.py", "bad").returncode != 0
assert run("build_vault.py", "nosuch").returncode != 0
assert run("build_vault.py", "work", "--version", "v7").returncode != 0

# 6. validate.py rejects a non-.md file in a vault
open(f"{out}/work/by-subject/alpha/_subject.json", "w").write("{}")
assert run("validate.py", env={"DVS_VAULT": f"{out}/work"}).returncode != 0

# 7. configure.py ADD_TO_VAULTS: appends to the Subjects list, skips "all" recipes, typo fails before any write
cfg0 = open(f"{tmp}/sources.json").read()
r = run("configure.py", env={"SOURCES": "gamma", "ADD_TO_VAULTS": "work,home"})
assert r.returncode == 0, r.stderr
w = open(f"{tmp}/gnosis-vaults/work/recipe.md").read()
assert "- beta\n- gamma\n\n## Notes" in w, w
assert open(f"{tmp}/gnosis-vaults/home/recipe.md").read().count("- ") == 1, "all recipe untouched"
r = run("configure.py", env={"SOURCES": "beta", "ADD_TO_VAULTS": "wrok"})
assert r.returncode != 0 and "no recipe" in r.stderr and open(f"{tmp}/sources.json").read() == json.dumps(json.loads(cfg0), indent=2) + "\n"
assert run("configure.py", env={"SOURCES": "all", "ADD_TO_VAULTS": "work"}).returncode != 0
r = run("configure.py", env={"SOURCES": "gamma", "ADD_TO_VAULTS": "work"})
assert open(f"{tmp}/gnosis-vaults/work/recipe.md").read() == w, "adding twice is a no-op"
# 8. recipe line that is not '- <kebab-name>' fails instead of silently dropping a subject
write("gnosis-vaults/typo/recipe.md", "# typo\n\n## Subjects\n\n- alpha\n- beta  # note\n")
r = run("build_vault.py", "typo")
assert r.returncode != 0 and "bad subject line" in r.stderr, r.stderr

# 9. half-built library folder (no _subject.json) is not a subject, even for "all"
write("library/halfbuilt/general/x.md", "# x\n\nhalf built folder text that is long enough\n")
assert run("build_vault.py", "home").returncode == 0 and "halfbuilt" not in os.listdir(f"{out}/home/by-subject")

# 10. root index shards under the 4 KB cap when a vault has many subjects
for i in range(60):
    s = f"s{i:02d}-a-fairly-long-subject-name"
    write(f"library/{s}/index.md", sync.fm(f"{s} index", s, [s], "https://x.dev", "v1", "Find.", []) + f"# {s} index\n\n- body line for {s}\n")
    write(f"library/{s}/_subject.json", json.dumps({"name": s, "source_version": "some fairly long source version label v1"}))
r = run("build_vault.py", "home")
assert r.returncode == 0, r.stderr
idx = [f for f in os.listdir(f"{out}/home") if f.startswith("index")]
assert len(idx) > 1 and all(os.path.getsize(f"{out}/home/{f}") < 4096 for f in idx), idx
assert "(index-2.md)" in open(f"{out}/home/index.md").read()
assert run("validate.py", env={"DVS_VAULT": f"{out}/home"}).returncode == 0
assert run("build_vault.py", "work", "--version").returncode != 0, "missing option value is an error, not a traceback"

# delta: --only ships the named subjects + root index at full-vault paths; full vault still built; bad names fail
r = run("build_vault.py", "work", "--version", "2026.11.25.4", "--only", "beta")
assert r.returncode == 0, r.stdout + r.stderr
dz = zipfile.ZipFile(f"{out}/gnosis-vault-work-2026.11.25.4-delta.zip")
assert sorted(dz.namelist()) == ["by-subject/beta/general/beta-b.md", "by-subject/beta/index.md", "index.md"], dz.namelist()
assert "by-subject/alpha/index.md" in dz.read("index.md").decode(), "delta root index still lists every vault subject"
assert sorted(os.listdir(f"{out}/work/by-subject")) == ["alpha", "beta", "gamma"], "full vault folder still built (step 7 added gamma)"
assert "Delta: beta" in r.stdout, r.stdout
assert run("build_vault.py", "work", "--only", "s00-a-fairly-long-subject-name").returncode != 0, "subject outside the recipe"
assert run("build_vault.py", "_all", "--only", "beta").returncode != 0
print("vaultcheck OK")
