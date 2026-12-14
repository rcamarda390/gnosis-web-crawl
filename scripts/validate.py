#!/usr/bin/env python3
"""Validate a built vault for gnosis-mcp. Exit 1 on errors, warnings never fail.
DVS_VAULT selects the tree (default build/_all = every library subject, from build_vault.py _all)."""
import glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sync import fenced  # one fence rule for build and validate

ROOT = os.environ.get("DVS_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = os.environ.get("DVS_VAULT") or f"{ROOT}/build/_all"
FIELDS = ["title", "category", "audience", "tags", "source_url", "last_reviewed",
          "verified_against", "task", "relates_to"]
MAX_FILE, HARD_FILE, CHUNK = 6500, 8192, 2000  # project soft cap warns, runaway cap errors; gnosis default chunk size

if not os.path.isfile(f"{VAULT}/index.md"):
    sys.exit(f"validate: {VAULT}/index.md missing. Build first: python3 scripts/build_vault.py _all")
files = sorted(glob.glob(f"{VAULT}/**/*.md", recursive=True))
INDEX = re.compile(r"index(-\d+)?\.md")  # index.md and its shards index-2.md ...
content = [p for p in files if not INDEX.fullmatch(os.path.basename(p))]
names = [os.path.basename(p)[:-3] for p in content]
slugs = set(names)
errors, warns = [], []
# partial vault (selective crawl): targets that are not on disk but are in the manifest are fine, the full vault has them
KNOWN = set()
if os.environ.get("DVS_PARTIAL"):
    with open(f"{ROOT}/state/manifest.json") as f:
        for so in json.load(f)["sources"].values():
            for pg in so["pages"].values():
                KNOWN |= {f"by-subject/{o['path']}" for o in pg["outputs"]}
slugs |= {os.path.basename(k)[:-3] for k in KNOWN}


def outside_fences(text):
    return "\n".join(l for l, inside, _ in fenced(text.split("\n")) if not inside)


# gnosis ingests .json/.txt/.csv/... and _ or dot files too: a vault ships markdown only
for d, _, fs in os.walk(VAULT):
    for fn in fs:
        if not fn.endswith(".md") or fn.startswith(("_", ".")):
            errors.append(f"{os.path.relpath(os.path.join(d, fn), VAULT)}: not shippable (vault holds .md files only, no _ or dot files)")

for n in sorted({n for n in names if names.count(n) > 1}):
    errors.append(f"duplicate basename: {n}")

for p in files:
    text = open(p, encoding="utf-8").read()
    rel = os.path.relpath(p, VAULT)
    is_index = bool(INDEX.fullmatch(os.path.basename(p)))
    if len(text) < 50:
        errors.append(f"{rel}: under 50 chars (gnosis skip-rule)")
    end = text.find("\n---\n", 4) if text.startswith("---\n") else -1
    if end == -1:
        errors.append(f"{rel}: missing or unterminated frontmatter")
        continue
    fm, body = text[4:end], text[end + 5:]
    for f in FIELDS:
        if not re.search(rf"^{f}:", fm, re.M):
            errors.append(f"{rel}: frontmatter missing '{f}'")
    if [o for *_, o in fenced(text.split("\n"))][-1:] == [True]:
        errors.append(f"{rel}: unbalanced code fence")
    prose = re.sub(r"`[^`\n]*`", "", outside_fences(body))  # fence-aware: bash [[ ]], TOML [[t]], $[[ ]] are not links
    for wl in re.findall(r"(?<!\$)\[\[([^\]]+)\]\]", prose):
        if wl.split("|")[0].strip() not in slugs:
            errors.append(f"{rel}: wikilink [[{wl}]] does not resolve")
    m = re.search(r"^relates_to:[^\n]*((?:\n[ \t]+-[^\n]*)*)", fm, re.M)  # gnosis format: YAML list of vault-root paths
    for r in re.findall(r"^[ \t]+-[ \t]+(\S+)", m.group(1) if m else "", re.M):
        if not os.path.isfile(f"{VAULT}/{r}") and r not in KNOWN:
            errors.append(f"{rel}: relates_to '{r}' does not resolve")
    if re.search(r"^relates_to:[ \t]*\S", fm, re.M):
        errors.append(f"{rel}: relates_to must be a YAML list (gnosis splits inline values on commas)")
    for href in re.findall(r"(?<!!)\[[^\]\n]*\]\(([^)\s]+)\)", outside_fences(body)):
        t = href.split("#")[0]
        if t.endswith(".md") and not t.startswith(("http://", "https://")) and not os.path.isfile(f"{VAULT}/{t}") and t not in KNOWN:
            errors.append(f"{rel}: link to non-existent vault file {t}")
    if len(re.findall(r"^# ", outside_fences(body), re.M)) != 1:
        errors.append(f"{rel}: needs exactly one H1")
    if not is_index:
        g = lambda k: (re.search(rf"^{k}:\s*(.*)$", fm, re.M) or [None, ""])[1].strip()
        try:
            want = (f"> Source: {g('source_url')} · Verified against: {json.loads(g('verified_against'))}"
                    f" · Last reviewed: {g('last_reviewed')} · Task: {json.loads(g('task'))}")
        except ValueError:
            want = None
        if want is None or want not in body:
            errors.append(f"{rel}: body blockquote missing or differs from frontmatter")
        if len(text) > MAX_FILE:
            big = any(len(b) > CHUNK for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S))
            (warns if big or len(text) <= HARD_FILE else errors).append(f"{rel}: {len(text)} chars, over {MAX_FILE}")
        # code spans dropped first: sync keeps spans holding ** (globs like /v1/**), they are not bold
        if re.search(r"\*\*(?=\S)(?:(?!\*\*|\n[ \t]*\n).)+?\*\*", re.sub(r"`[^`\n]+`", "", outside_fences(body)), re.S):
            errors.append(f"{rel}: bold text (vault rule: no bold)")
        if re.search(r"`[^`\n]+`", outside_fences(body)):
            warns.append(f"{rel}: inline backticks left (vault rule: use code blocks)")  # warn: [[ ]] spans are kept on purpose
        h2 = re.findall(r"^## (.+)$", outside_fences(body), re.M)
        for d in {x for x in h2 if h2.count(x) > 1}:
            warns.append(f"{rel}: duplicate H2 '{d}'")
        for sec in re.split(r"^## ", body, flags=re.M)[1:]:
            if len(sec) > CHUNK + 50:
                warns.append(f"{rel}: H2 '{sec.splitlines()[0][:50]}' is {len(sec)} chars, over chunk size {CHUNK}")

print(f"{len(files)} files checked, {len(warns)} warnings")
for w in warns[:15]:
    print(" warn:", w)
if errors:
    kinds = {}
    for e in errors:
        k = re.sub(r"^\S+: ", "", e)
        k = re.sub(r"\[\[.*?\]\]|'[^']*'", "...", k)
        kinds[k] = kinds.get(k, 0) + 1
    print(f"\n{len(errors)} error(s), by kind: {kinds}")
    for e in errors[:50]:
        print(" -", e)
    sys.exit(1)
print("All checks passed.")
