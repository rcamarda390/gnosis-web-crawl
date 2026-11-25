#!/usr/bin/env python3
"""Edit sources.json (and vault recipes) from workflow inputs. env: NEW_NAME NEW_TYPE NEW_TARGET WIDEN SOURCES ADD_TO_VAULTS.
Prints the source selection (empty = all)."""
import json, os, re, sys

CFG = os.environ.get("DVS_CONFIG") or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sources.json")
env = lambda k: os.environ.get(k, "").strip()
name, typ, target, widen, sel = env("NEW_NAME"), env("NEW_TYPE"), env("NEW_TARGET"), env("WIDEN").split(), env("SOURCES")
vaults = [v.strip() for v in env("ADD_TO_VAULTS").split(",") if v.strip()]
RECIPES = os.path.join(os.path.dirname(os.path.abspath(CFG)), "gnosis-vaults")
cfg = json.load(open(CFG))
by = {s["name"]: s for s in cfg["sources"]}


def die(msg):
    sys.exit(f"configure: {msg}")


if name:
    if name in by or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        die(f"new_name '{name}' must be lowercase kebab-case and not already in sources.json")
    if not target:
        die("new_target required with new_name (llms: index URL, github_docs: repo URL, sphinx_html: space-separated page URLs)")
    label = f"{name} snapshot"
    if typ == "llms":
        src = {"index": target, "version_label": label}
    elif typ == "github_docs":
        src = {"repo": target, "paths": ["README.md", "docs/"]}
    elif typ == "sphinx_html":
        src = {"pages": target.split(), "version_label": label}
    else:
        die("new_type must be llms, github_docs or sphinx_html")
    cfg["sources"].append({"name": name, "type": typ, **src})
    sel = name
elif widen:
    names = [n for n in sel.split(",") if n]
    if len(names) != 1 or names[0] not in by:
        die("widen needs exactly one existing source name in 'sources'")
    s = by[names[0]]
    for w in widen:
        if w.startswith("http"):  # page URL: llms extra_pages, sphinx_html pages
            key = "pages" if s["type"] == "sphinx_html" else "extra_pages"
            if s["type"] == "github_docs":
                die("github_docs widens by repo path prefix, not URL")
            s.setdefault(key, [])
            s[key] += [w] if w not in s[key] else []
        elif w.startswith("^"):  # path regex: llms include
            if s["type"] != "llms" or not s.get("include"):
                die("regex widen needs an llms source that already has an include list; give page URLs instead")
            s["include"] += [w] if w not in s["include"] else []
        else:  # repo path prefix
            if s["type"] != "github_docs":
                die(f"'{w}': use page URLs (llms, sphinx_html) or ^regex (llms with include)")
            s["paths"] += [w] if w not in s["paths"] else []
if vaults:  # checked before any write, so a typo fails the run before crawling
    subjects = [name] if name else [n for n in sel.split(",") if n]
    if not subjects or "all" in subjects or any(s not in by and s != name for s in subjects):
        die("add_to_vaults needs new_name or explicit existing source names in 'sources' (not all)")
    for v in vaults:
        path = os.path.join(RECIPES, v, "recipe.md")
        if not os.path.isfile(path):
            die(f"add_to_vaults: no recipe gnosis-vaults/{v}/recipe.md")
        if not any(l.strip().lower() == "## subjects" for l in open(path, encoding="utf-8")):
            die(f"gnosis-vaults/{v}/recipe.md has no '## Subjects' heading")
    for v in vaults:
        path = os.path.join(RECIPES, v, "recipe.md")
        lines = open(path, encoding="utf-8").read().rstrip("\n").split("\n")
        start = next((i for i, l in enumerate(lines) if l.strip().lower() == "## subjects"), None)
        if start is None:
            die(f"gnosis-vaults/{v}/recipe.md has no '## Subjects' heading")
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("#")), len(lines))
        have = {l.strip()[2:].strip() for l in lines[start + 1:end] if l.strip().startswith("- ")}
        if "all" in have:
            continue  # recipe already takes every library subject
        last = max([i for i in range(start + 1, end) if lines[i].strip().startswith("- ")], default=start)
        new = [f"- {s}" for s in subjects if s not in have]
        lines[last + 1:last + 1] = ([""] if last == start else []) + new
        open(path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
json.dump(cfg, open(CFG, "w"), indent=2)
open(CFG, "a").write("\n")
print("" if sel == "all" else sel)
