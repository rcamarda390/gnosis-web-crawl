#!/usr/bin/env python3
"""Validate the gnosis-mcp vault: min size, frontmatter, fence balance,
wikilink resolution, oversized files/blocks."""
import glob, re, os, sys

ROOT = "/tmp/gitlab-vault/vault"
files = sorted(glob.glob(f"{ROOT}/**/*.md", recursive=True))
errors = []
slugs = {os.path.splitext(os.path.basename(p))[0] for p in files}

for p in files:
    text = open(p).read()
    rel = os.path.relpath(p, ROOT)

    if len(text) < 50:
        errors.append(f"{rel}: under 50 chars (gnosis skip-rule)")

    if not text.startswith("---\n"):
        errors.append(f"{rel}: missing frontmatter")
    else:
        end = text.find("\n---\n", 4)
        if end == -1:
            errors.append(f"{rel}: unterminated frontmatter")
        else:
            fm = text[4:end]
            for field in ["title", "category", "audience", "tags", "source_url",
                          "last_reviewed", "verified_against", "task", "relates_to"]:
                if not re.search(rf"^{field}:", fm, re.M):
                    errors.append(f"{rel}: frontmatter missing '{field}'")

    fence_count = text.count("```")
    if fence_count % 2 != 0:
        errors.append(f"{rel}: unbalanced code fence ({fence_count} ``` markers)")

    # ponytail: skip $[[ ... ]] -- that's GitLab's own CI/CD expression syntax,
    # not a gnosis wikilink (real wikilinks are never $-prefixed)
    for wl in re.findall(r"(?<!\$)\[\[([^\]]+)\]\]", text):
        target = wl.split("|")[0].strip()
        if target not in slugs:
            errors.append(f"{rel}: wikilink [[{target}]] does not resolve")

    if "index" not in os.path.basename(p) and len(text) > 6500:
        errors.append(f"{rel}: oversized ({len(text)} bytes)")

    # single code block too large for the chunk target
    for block in re.findall(r"```.*?\n(.*?)```", text, re.S):
        if len(block) > 4200:
            errors.append(f"{rel}: single code block {len(block)} bytes exceeds chunk size")

print(f"{len(files)} files checked")
if errors:
    print(f"\n{len(errors)} issue(s):")
    for e in errors:
        print(" -", e)
    sys.exit(1)
else:
    print("All checks passed.")
