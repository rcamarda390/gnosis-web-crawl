#!/usr/bin/env python3
"""Edit sources.json from workflow inputs. env: NEW_NAME NEW_TYPE NEW_TARGET WIDEN SOURCES. Prints the source selection (empty = all)."""
import json, os, re, sys

CFG = os.environ.get("DVS_CONFIG") or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sources.json")
env = lambda k: os.environ.get(k, "").strip()
name, typ, target, widen, sel = env("NEW_NAME"), env("NEW_TYPE"), env("NEW_TARGET"), env("WIDEN").split(), env("SOURCES")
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
json.dump(cfg, open(CFG, "w"), indent=2)
open(CFG, "a").write("\n")
print("" if sel == "all" else sel)
