#!/usr/bin/env python3
"""Validate the vault for gnosis-mcp. Exit 1 on errors, warnings never fail."""
import glob, os, re, sys

ROOT = os.environ.get("DVS_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VAULT = f"{ROOT}/vault"
FIELDS = ["title", "category", "audience", "tags", "source_url", "last_reviewed",
          "verified_against", "task", "relates_to"]
MAX_FILE, MAX_BLOCK = 8192, 4200

files = sorted(glob.glob(f"{VAULT}/**/*.md", recursive=True))
content = [p for p in files if os.path.basename(p) != "index.md"]
names = [os.path.basename(p)[:-3] for p in content]
slugs = set(names)
errors, warns = [], []

for n in sorted({n for n in names if names.count(n) > 1}):
    errors.append(f"duplicate basename: {n}")

for p in files:
    text = open(p, encoding="utf-8").read()
    rel = os.path.relpath(p, VAULT)
    if len(text) < 50:
        errors.append(f"{rel}: under 50 chars (gnosis skip-rule)")
    end = text.find("\n---\n", 4) if text.startswith("---\n") else -1
    if end == -1:
        errors.append(f"{rel}: missing or unterminated frontmatter")
        continue
    fm = text[4:end]
    for f in FIELDS:
        if not re.search(rf"^{f}:", fm, re.M):
            errors.append(f"{rel}: frontmatter missing '{f}'")
    if sum(1 for l in text.split("\n") if l.strip().startswith("```")) % 2:
        errors.append(f"{rel}: unbalanced code fence")
    for wl in re.findall(r"(?<!\$)\[\[([^\]]+)\]\]", text):
        if wl.split("|")[0].strip() not in slugs:
            errors.append(f"{rel}: wikilink [[{wl}]] does not resolve")
    m = re.search(r"^relates_to:\s*\[(.*)\]\s*$", fm, re.M)
    for r in re.findall(r'"([^"]+)"', m.group(1) if m else ""):
        if r not in slugs:
            errors.append(f"{rel}: relates_to '{r}' does not resolve")
    big = [len(b) for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S) if len(b) > MAX_BLOCK]
    for n in big:
        warns.append(f"{rel}: single code block {n} bytes (gnosis will not split it)")
    if os.path.basename(p) != "index.md" and len(text) > MAX_FILE:
        # a file is only an error when it is oversized for a reason the splitter could have fixed
        (warns if big else errors).append(f"{rel}: {len(text)} chars, over {MAX_FILE}")

print(f"{len(files)} files checked, {len(warns)} warnings")
for w in warns[:20]:
    print(" warn:", w)
if errors:
    print(f"\n{len(errors)} error(s):")
    for e in errors[:50]:
        print(" -", e)
    sys.exit(1)
print("All checks passed.")
