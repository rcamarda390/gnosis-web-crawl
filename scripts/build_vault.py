#!/usr/bin/env python3
"""Assemble one gnosis vault from library/ by its recipe, then zip it. stdlib only, no network.

usage: build_vault.py <vault> [--version V] [--commit SHA] [--out DIR] [--only S1,S2]
  <vault>    folder name under gnosis-vaults/ (its recipe.md lists library subjects, or "- all").
             "_all" = every library subject, built for validation only, never zipped.
  --version  default YYYY.MM.DD.0 (local build). CI passes YYYY.MM.DD.N.
  --commit   default: git rev-parse HEAD, else "unknown".
  --out      default build/
  --only     delta zip: only these recipe subjects plus the root index files, same paths as the full
             vault, so ingesting its folder (no --prune) adds or updates just them. Zip gets a -delta suffix.

Output: <out>/<vault>/ (index.md + by-subject/<subject>/...), <out>/<vault>.report.md,
        <out>/gnosis-vault-<vault>-<V>.zip with index.md and by-subject/ at the zip root.
"""
import datetime, json, os, re, shutil, subprocess, sys, zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sync import LIB, LINK, ROOT, STATE, fenced, fm  # one library path, link and fence rule for both scripts

RECIPES = f"{ROOT}/gnosis-vaults"
MIN_CHARS = 50  # gnosis skips files whose stripped text is under 50 chars


def die(msg):
    sys.exit(f"build_vault: {msg}")


def library_subjects():
    """Folders sync.py finished: they carry _subject.json. Half-built or hand-made folders are not subjects."""
    return sorted(d for d in os.listdir(LIB) if os.path.isfile(f"{LIB}/{d}/_subject.json")) if os.path.isdir(LIB) else []


def read_recipe(name):
    """Lines '- <subject>' under '## Subjects', up to the next heading. '- all' = every library subject."""
    path = f"{RECIPES}/{name}/recipe.md"
    if not os.path.isfile(path):
        die(f"no recipe at gnosis-vaults/{name}/recipe.md")
    subs, inside = [], False
    for line in open(path, encoding="utf-8"):
        if line.startswith("#"):
            inside = line.strip().lower() == "## subjects"
            continue
        if inside and line.strip().startswith("-"):
            m = re.match(r"\s*-\s+([a-z0-9][a-z0-9-]*)\s*$", line)
            if not m:  # a silently skipped line would drop a subject from a strict allowlist
                die(f"recipe {name}: bad subject line {line.strip()!r} (want '- <kebab-name>' alone on the line)")
            subs.append(m.group(1))
    return subs


def resolve(name):
    have = library_subjects()
    subs = ["all"] if name == "_all" else read_recipe(name)
    if not subs:
        die(f"recipe {name} lists no subjects")
    if "all" in subs:
        if not have:  # fresh checkout before the library is populated: never ship an index-only vault
            die("library/ has no subjects (none with _subject.json). Populate it first: docs-sync sources=all full=true")
        return have
    missing = [s for s in subs if s not in have]
    if missing:
        die(f"recipe {name}: not in library/: {', '.join(missing)}")
    return sorted(dict.fromkeys(subs))


def page_urls():
    """by-subject/<output path> -> source page URL, from the manifest."""
    try:
        st = json.load(open(STATE))
    except FileNotFoundError:
        return {}
    return {f"by-subject/{o['path']}": p["url"] for so in st["sources"].values()
            for p in so["pages"].values() for o in p.get("outputs", [])}


def externalize(text, keep, urls):
    """Links into subjects outside this vault -> source URL (label only if unknown); relates_to entries outside -> dropped."""
    n = [0]
    def outside(href):
        m = re.match(r"by-subject/([^/]+)/", href)
        return m and m.group(1) not in keep

    def one(m):
        label, href = m.groups()
        if not outside(href):
            return m.group(0)
        n[0] += 1
        url = urls.get(href.split("#")[0])
        return f"[{label}]({url})" if url else label

    head, sep, body = text.partition("\n---\n\n") if text.startswith("---\n") else ("", "", text)
    if sep:
        head = "\n".join(l for l in head.split("\n") if not (re.match(r"\s+-\s+by-subject/", l) and outside(l.split("- ", 1)[1].strip())))
    body = "\n".join(l if inside else LINK.sub(one, l) for l, inside, _ in fenced(body.split("\n")))
    return head + sep + body, n[0]


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        die(__doc__)
    name = args[0]
    def opt(k, d):
        if k not in args:
            return d
        i = args.index(k) + 1
        if i >= len(args) or args[i].startswith("--"):
            die(f"{k} needs a value")
        return args[i]
    if name != "_all" and not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        die(f"vault name '{name}' must be kebab-case")
    version = opt("--version", datetime.datetime.now(datetime.timezone.utc).strftime("%Y.%m.%d") + ".0")
    if not re.fullmatch(r"\d{4}\.\d{2}\.\d{2}\.\d+", version):
        die(f"version '{version}' must be YYYY.MM.DD.N")
    commit = opt("--commit", None)
    if not commit:
        r = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True)
        commit = r.stdout.strip() or "unknown"
    out = os.path.abspath(opt("--out", f"{ROOT}/build"))

    subs = resolve(name)
    only = [s for s in opt("--only", "").split(",") if s.strip()]
    only = sorted(dict.fromkeys(s.strip() for s in only))
    if only and name.startswith("_"):
        die("--only needs a real vault, not _all")
    if [s for s in only if s not in subs]:
        die(f"--only: not in recipe {name}: {', '.join(s for s in only if s not in subs)}")
    keep, urls = set(subs), page_urls()
    dest = f"{out}/{name}"
    shutil.rmtree(dest, ignore_errors=True)
    files, ext_links = {}, 0
    for s in subs:
        for d, dirs, fs in os.walk(f"{LIB}/{s}"):
            dirs[:] = sorted(x for x in dirs if not x.startswith((".", "_")))
            for fn in sorted(fs):
                if not fn.endswith(".md") or fn.startswith((".", "_")):
                    continue  # gnosis ingests .json/.txt too: _subject.json and friends must never ship
                rel = os.path.relpath(os.path.join(d, fn), LIB)
                text, n = externalize(open(os.path.join(d, fn), encoding="utf-8").read(), keep, urls)
                ext_links += n
                target = f"{dest}/by-subject/{rel}"
                os.makedirs(os.path.dirname(target), exist_ok=True)
                with open(target, "w", encoding="utf-8") as f:
                    f.write(text)
                files[s] = files.get(s, 0) + 1

    def meta(s):
        try:
            return json.load(open(f"{LIB}/{s}/_subject.json"))
        except (FileNotFoundError, ValueError):
            return {}

    total = sum(files.values()) + 1  # + root index
    head = f"> Vault: {name} · Version: {version} · Built from: {commit} · Subjects: {len(subs)} · Files: {total}"
    lines = [f"- [{s}](by-subject/{s}/index.md): {files.get(s, 0)} files, {meta(s).get('source_version', 'unknown')}" for s in subs]
    title = f"gnosis vault {name} {version}"
    shards, cur, size = [], [], 0  # same 4 KB index cap as sync.write_index; next-shard link chains them
    for l in lines:
        if cur and size + len(l) + 1 > 3000:
            shards.append(cur)
            cur, size = [], 0
        cur.append(l)
        size += len(l) + 1
    shards.append(cur)
    os.makedirs(dest, exist_ok=True)
    for k, sh in enumerate(shards):
        t = title if k == 0 else f"{title} (part {k + 1})"
        nav = [f"- [{title} part {k + 2}](index-{k + 2}.md)"] if k + 1 < len(shards) else []
        body = (f"{head}\n\n" if k == 0 else "") + "\n".join(sh + nav) + "\n"
        with open(f"{dest}/{'index.md' if k == 0 else f'index-{k + 1}.md'}", "w", encoding="utf-8") as f:
            f.write(fm(t, "root", ["index", f"vault-{name}"], "n/a", version, "Pick the subject folder for a question.", []) + f"# {t}\n\n" + body)
    total += len(shards) - 1

    ingest = sum(1 for d, _, fs in os.walk(dest) for fn in fs
                 if len(open(os.path.join(d, fn), encoding="utf-8").read().strip()) >= MIN_CHARS)
    zname = f"gnosis-vault-{name}-{version}{'-delta' if only else ''}.zip"
    # delta: whole vault is still built (validate.py checks it, index lists every subject); the zip takes a slice
    in_zip = lambda rel: not only or "/" not in rel or rel.split("/")[1] in only
    report = [f"# Vault build: {name} {version}", "", f"- Commit: {commit}", f"- Subjects: {len(subs)}",
              f"- Markdown files: {total} (gnosis ingests {ingest}; compare with get_graph_stats total_docs)",
              f"- Links to subjects outside this vault turned into URLs: {ext_links}"]
    if only:
        dz = sum(1 for d, _, fs in os.walk(dest) for fn in fs
                 if in_zip(os.path.relpath(os.path.join(d, fn), dest).replace(os.sep, "/")))
        report.append(f"- Delta: {', '.join(only)} + root index, {dz} files. Ingest its own folder, never with --prune")
    report += ["" if name.startswith("_") else f"- Zip: {zname}", "", "| Subject | Files | Source version |", "| --- | --- | --- |"]
    report += [f"| {s} | {files.get(s, 0)} | {meta(s).get('source_version', 'unknown')} |" for s in subs]
    with open(f"{out}/{name}.report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")

    if not name.startswith("_"):
        with zipfile.ZipFile(f"{out}/{zname}", "w", zipfile.ZIP_DEFLATED) as z:
            for d, _, fs in sorted(os.walk(dest)):
                for fn in sorted(fs):
                    p = os.path.join(d, fn)
                    rel = os.path.relpath(p, dest).replace(os.sep, "/")
                    if in_zip(rel):
                        z.write(p, rel)  # no wrapper folder: index.md at zip root
    print("\n".join(report))


if __name__ == "__main__":
    main()
