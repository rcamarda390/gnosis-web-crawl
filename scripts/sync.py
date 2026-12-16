#!/usr/bin/env python3
"""doc-vault-sync: fetch -> hash -> split -> library/<subject>/ (committed). stdlib only.
Vaults are assembled from the library by scripts/build_vault.py.

usage: sync.py {plan|sync|build|all|relink} [--source NAME[,NAME...]] [--full]
  plan   fetch + diff, write nothing
  sync   fetch + diff, write raw/ and state/manifest.json, delete removed pages
  build  split changed raw pages into library/ files, regenerate subject indexes and _subject.json
  all    sync then build
  relink point absolute links at pages now in the library to their vault-root paths (build does this when pages are added)
  --full refetch and rebuild every page, not only changed ones (raw/ is gitignored)
"""
import datetime, hashlib, html.parser, json, os, re, shutil, subprocess, sys, tempfile, time
import urllib.error, urllib.parse, urllib.request

ROOT = os.environ.get("DVS_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = os.environ.get("DVS_CONFIG") or f"{ROOT}/sources.json"
STATE, RAW, LIB = f"{ROOT}/state/manifest.json", f"{ROOT}/raw", f"{ROOT}/library"
# library/<subject>/... holds what a vault holds under by-subject/<subject>/...; links inside use the vault-root form
TODAY = datetime.date.today().isoformat()
MAX = 4200    # soft target per FILE (chars)
CHUNK = 2000  # gnosis default chunk size: every H2 section stays at or under this
DELAY = float(os.environ.get("DVS_DELAY", "0.2"))
RETRY = float(os.environ.get("DVS_RETRY", "1"))


# ---------- http / cleaning ----------
def get_tinyfish(url, fmt="html"):
    """text via TinyFish Fetch, or None on 404. The agent proxy adds the API key (network secret)."""
    # ponytail: one URL per call. TinyFish allows 150 URLs/min per key, so DELAY must stay >= 0.4s.
    # format "html" returns the body as served for .md/.txt/JSON; "markdown" re-renders it (escapes _, drops code
    # indentation), so it is only used to convert HTML-only pages.
    body = json.dumps({"urls": [url], "format": fmt}).encode()
    req = urllib.request.Request("https://api.fetch.tinyfish.ai", data=body,
                                 headers={"Content-Type": "application/json"})
    for i in range(3):
        try:
            with urllib.request.urlopen(req, timeout=150) as r:
                res = json.loads(r.read())
        except urllib.error.HTTPError as e:
            # per-minute limit: wait and retry; daily allowance used up ("free_allowance_exhausted"): fail now
            if e.code != 429 or i == 2 or b"allowance" in e.read():
                raise
            time.sleep(60)
            continue
        # TinyFish sometimes wraps a raw .md body in <html><body>; a retry usually returns it bare
        if not (res["results"] and fmt == "html" and url.endswith(".md") and looks_html(res["results"][0]["text"])):
            break
        time.sleep(RETRY * (1 + i))
    if res["results"]:
        return res["results"][0]["text"]
    err = res["errors"][0]["error"] if res["errors"] else "no result"
    if err == "page_not_found":
        return None
    raise RuntimeError(f"tinyfish {url}: {err}")


_fc_last = [0.0]


def get_firecrawl(url, fmt="markdown"):
    """markdown of an HTML page via Firecrawl (fmt "rawHtml": the body as served), or None on 404.
    Needs FIRECRAWL_API_KEY (a dummy value works where the agent proxy injects the real key).
    Paced to FIRECRAWL_RPM requests a minute (default 10, the plan limit); a 429 waits a minute and retries."""
    body = json.dumps({"url": url, "formats": [fmt], "onlyMainContent": True}).encode()
    req = urllib.request.Request("https://api.firecrawl.dev/v2/scrape", data=body, headers={
        "Content-Type": "application/json", "Authorization": f"Bearer {os.environ['FIRECRAWL_API_KEY']}"})
    gap = 60 / float(os.environ.get("FIRECRAWL_RPM", "10"))
    for i in range(4):
        time.sleep(max(0, _fc_last[0] + gap - time.time()))
        _fc_last[0] = time.time()
        try:
            with urllib.request.urlopen(req, timeout=150) as r:
                res = json.loads(r.read())
            break
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == 3:
                raise
            time.sleep(60)
    data = res.get("data") or {}
    if data.get("metadata", {}).get("statusCode") == 404:
        return None
    if not res.get("success") or not data.get(fmt):
        raise RuntimeError(f"firecrawl {url}: {res.get('error') or 'no ' + fmt}")
    return data[fmt]


def page_markdown(url):
    """HTML-only page -> (markdown, error): Firecrawl first (when FIRECRAWL_API_KEY is set), then TinyFish."""
    err = None
    if os.environ.get("FIRECRAWL_API_KEY"):
        try:
            return get_firecrawl(url), None
        except Exception as e:
            err = f"{url}: {e}"
            print(f"  firecrawl failed, trying TinyFish: {err}", file=sys.stderr)
    try:
        return get_tinyfish(url, "markdown"), None
    except Exception as e:
        return None, "; ".join(x for x in (err, f"{url}: {e}") if x)


def get(url):
    """text, or None on 404. Raises after 3 tries on anything else."""
    if os.environ.get("DVS_FETCHER") == "tinyfish":
        return get_tinyfish(url)
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "doc-vault-sync/1"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if i == 2:
                raise
        except Exception:
            if i == 2:
                raise
        time.sleep(RETRY * (1 + i))


FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def clean(text):
    text = text.replace("\r\n", "\n")
    meta = {}
    m = FM.match(text)
    if m:
        for line in m.group(1).split("\n"):
            k, _, v = line.partition(":")
            if k.strip() == "title":
                meta["title"] = v.strip().strip("\"'")
        text = text[m.end():]
    # Mintlify prepends a "Documentation Index ... llms.txt" blockquote, after a blank line when an agent: front matter precedes it
    text = re.sub(r"\A\s*(?:>[^\n]*\n)+\s*",
                  lambda m: "" if "llms.txt" in m.group(0) else m.group(0), text)
    text = strip_comments(text)
    text = "\n".join(l.rstrip() for l in text.split("\n"))
    text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
    lines = text.rstrip("\n").split("\n")
    if lines[-1].startswith("```") and sum(l.startswith("```") for l in lines) % 2:
        text = "\n".join(lines[:-1]) + "\n"  # stray closing fence at EOF in the source
    if meta.get("title") and not re.match(r"#\s", text):
        text = f"# {meta['title']}\n\n{text}"
    return one_h1(text)


def fenced(lines):
    """yield (line, inside, open_after). inside: line is fence content or a fence delimiter.
    A fence closes on the same character, at least as long as the opener, with no info string,
    so a three-backtick block nested in a four-backtick block stays inside."""
    mark = None
    for l in lines:
        m = re.match(r"\s*(`{3,}|~{3,})(.*)$", l)
        if mark is None:
            if m:
                mark = m.group(1)
            yield l, bool(m), bool(m)
        else:
            if m and m.group(1)[0] == mark[0] and len(m.group(1)) >= len(mark) and not m.group(2).strip():
                mark = None
            yield l, True, mark is not None


def strip_comments(text):
    """Drop HTML comments that start a line outside fences. A commented-out code block
    ("<!--", fence, "``` -->") would otherwise leave an unclosed fence."""
    state, out, comment = {"open": False}, [], False

    def lines():
        nonlocal comment
        for l in text.split("\n"):
            if comment:
                comment = "-->" not in l
            elif not state["open"] and l.lstrip().startswith("<!--"):
                comment = "-->" not in l.lstrip()[4:]
            else:
                yield l

    for l, _, open_after in fenced(lines()):  # fenced reads lazily: state is current when the next line is produced
        state["open"] = open_after
        out.append(l)
    return "\n".join(out)


def one_h1(text):
    """Keep the first H1 outside fences, demote later ones to H2 (validate and build need exactly one)."""
    out, seen = [], False
    for l, inside, _ in fenced(text.split("\n")):
        if not inside and l.startswith("# "):
            if seen:
                l = "#" + l
            seen = True
        out.append(l)
    return "\n".join(out)


def looks_html(t):
    return "<html" in t[:500].lower() or t.lstrip()[:15].lower().startswith("<!doctype")


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def url_key(url):
    p = urllib.parse.urlparse(url).path
    return re.sub(r"(/index)?\.?(mdx?|html)?$", "", p).strip("/") or "index"


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def outname(name, key):
    segs = [slugify(s) for s in key.split("/")]
    # ponytail: slug collisions (a-b vs a/b) not detected here; validate.py flags duplicate basenames
    return f"{name}-{'-'.join(segs)}", (segs[0] if len(segs) > 1 else "general")


# ---------- adapters: (src, source_state) -> (meta, pages|None, errors) ----------
# pages: {key: (source_url, cleaned_text)}; None = source unchanged, skip.
# errors: [(key|None, message)]; a failed key is never treated as removed.
def fetch_llms(src, so):
    """follow_links: also crawl every same-site link found in fetched pages, at any depth (include/exclude still
    apply, max_pages caps it). html_pages: a page with no .md version is converted (Firecrawl, then TinyFish)."""
    host = urllib.parse.urlparse(src["index"]).netloc
    site = host.removeprefix("www.")
    # relative links (headroom llms.txt uses /docs/x) resolve against the index URL, or the page they are on
    # Firecrawl escapes markdown in URLs (page\#anchor): unescape before resolving
    links = lambda t, base=src["index"]: [urllib.parse.urljoin(base, re.sub(r"\\(.)", r"\1", u)).split("#")[0].split("?")[0]
                                          for u in re.findall(r"\]\(((?:https?://|/)[^)\s]+)\)", t)]
    idx = get(src["index"])
    if not idx:
        raise RuntimeError("index fetch failed or empty")
    urls = links(idx)
    for pat in src.get("follow_indexes", []):  # ponytail: one level of sub-indexes
        for u in [x for x in urls if re.search(pat, x)]:
            sub = get(u)
            if sub:
                urls += links(sub)

    def wanted(u):
        p = urllib.parse.urlparse(u)
        if p.netloc.removeprefix("www.") != site or "/_llms/" in p.path:
            return False
        if src.get("follow_links") and os.path.splitext(p.path)[1] not in ("", ".md", ".mdx", ".html", ".htm"):
            return False  # assets: .json, .txt, .png, .mp4 ...
        if any(re.search(x, p.path) for x in src.get("exclude", [])):
            return False
        inc = src.get("include")
        return not inc or any(re.search(x, p.path) for x in inc)

    on_site = lambda u: urllib.parse.urlparse(u)._replace(netloc=host).geturl()  # x.dev and www.x.dev: one URL
    listed = [on_site(u) for u in dict.fromkeys(urls) if wanted(u)]
    listed += [u for u in src.get("extra_pages", []) if u not in listed]
    if not listed:
        raise RuntimeError("index yielded no pages after include/exclude")
    queue, seen = list(listed), {url_key(u) for u in listed}
    cap = src.get("max_pages", 500)
    pages, errs = {}, []
    while queue:
        u = queue.pop(0)
        key = url_key(u)
        cands = [u] if u.endswith(".md") else [u.rstrip("/") + x for x in src.get("page_suffixes", [".md"])]
        if urllib.parse.urlparse(u).path in ("", "/"):  # site root: x.dev.md is another host
            cands = [u.rstrip("/") + "/index.md"]
        text, err = None, None
        for c in cands:
            try:
                text = get(c)
            except Exception as e:
                text, err = None, f"{c}: {e}"
            if text and c.endswith(".md") and os.environ.get("DVS_FETCHER") == "tinyfish" and os.environ.get("FIRECRAWL_API_KEY"):
                try:  # TinyFish can HTML-escape a .md body (&gt;) or wrap it; Firecrawl rawHtml returns it as served
                    text = get_firecrawl(c, "rawHtml") or text
                except Exception as e:
                    print(f"  firecrawl failed, kept TinyFish copy: {c}: {e}", file=sys.stderr)
            if text and looks_html(text):
                text, err = None, f"{c}: server returned HTML, not markdown"
            if text:
                break
        if not text and src.get("html_pages") and not u.endswith(".md"):
            text, err = page_markdown(u)
            text = text and drop_before_h1(text)  # breadcrumb links (vs: "All comparisons") precede the H1
        if os.environ.get("DVS_PROGRESS"):
            print(f"  [{len(pages) + 1}/{len(seen)}] {'ok ' if text else 'no '} {u}", file=sys.stderr)
        if text:
            pages[key] = (u, clean(text))
            for v in links(text, u) if src.get("follow_links") else []:
                if wanted(v) and url_key(v) not in seen:
                    if len(seen) >= cap:
                        errs.append((None, f"max_pages {cap} reached; {v} and later links not crawled"))
                        queue = []
                        break
                    seen.add(url_key(v))
                    queue.append(on_site(v))
        elif u in listed or (err and src.get("html_pages")):  # a discovered dead or HTML-only link is not a crawl error
            errs.append((key, err or f"{u}: 404"))
        time.sleep(DELAY)
    return {"version": f"{src['version_label']} {TODAY}"}, pages, errs


def fetch_git(src, so):
    repo, ref = src["repo"], src.get("ref", "HEAD")
    head = subprocess.check_output(["git", "ls-remote", repo, ref], text=True).split()[0]
    if so.get("head") == head:
        return {"head": head, "version": so["version"]}, None, []
    tmp = tempfile.mkdtemp()
    try:
        r = f"{tmp}/r"
        subprocess.check_call(["git", "clone", "-q", "--depth", "1"]
                              + (["--branch", ref] if ref != "HEAD" else []) + [repo, r])
        date = subprocess.check_output(["git", "-C", r, "log", "-1", "--format=%cs"], text=True).strip()
        pages = {}
        for dp, dn, fn in os.walk(r):
            dn[:] = [d for d in dn if d != ".git"]
            for f in fn:
                rel = os.path.relpath(os.path.join(dp, f), r)
                if not rel.lower().endswith((".md", ".mdx")):
                    continue
                if not any(rel.startswith(p) for p in src["paths"]):
                    continue
                if any(x in rel for x in src.get("exclude", [])):
                    continue
                with open(os.path.join(dp, f), encoding="utf-8", errors="replace") as fh:
                    pages[os.path.splitext(rel)[0]] = (
                        f"{repo.removesuffix('.git')}/blob/{ref}/{rel}", clean(fh.read()))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if not pages:
        raise RuntimeError("no markdown files matched paths")
    return {"head": head, "version": f"{os.path.basename(repo.removesuffix('.git'))}@{head[:7]} ({date})"}, pages, []


def fetch_pypi(src, so):
    pkg = src["package"]
    raw = get(f"https://pypi.org/pypi/{pkg}/json")
    if not raw:
        raise RuntimeError("pypi 404")
    info = json.loads(raw)["info"]
    ver = info["version"]
    return ({"version": f"{pkg} {ver}", "salt": ver},
            {"readme": (f"https://pypi.org/project/{pkg}/", clean(info.get("description") or ""))}, [])


class Sphinx(html.parser.HTMLParser):
    """Sphinx body HTML -> markdown. Inline code stays plain text (vault: no inline backticks)."""
    SKIP = {"script", "style", "svg", "button", "nav"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip, self.pre, self.href, self.lists, self.h1 = [], 0, False, [], [], 0  # pre: False or opening-fence index
        self.head = self.cell = False

    def handle_starttag(self, tag, a):
        a, c = dict(a), (dict(a).get("class") or "")
        if tag in self.SKIP or any(x in c for x in ("headerlink", "toctree-wrapper", "viewcode-link", "footnote-reference")):
            self.skip += 1
        elif self.skip:
            self.skip += 1
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.h1 += tag == "h1"
            self.head = True
            # sphinx emits h1 for nested sections too: keep the first, demote the rest
            self.out.append(f"\n\n{'#' * (2 if tag == 'h1' and self.h1 > 1 else int(tag[1]))} ")
        elif tag == "pre":
            self.pre = len(self.out)  # index of the opening fence, sized at </pre>
            self.out.append("\n\n```\n")
        elif tag in ("ul", "ol"):
            self.lists.append(tag)
        elif tag == "li":
            self.out.append("\n" + "  " * (len(self.lists) - 1) + ("- " if self.lists[-1:] == ["ul"] else "1. "))
        elif tag in ("td", "th"):
            self.cell = True
        elif tag in ("p", "div", "table", "blockquote"):
            self.out.append(" " if self.cell and tag in ("p", "div") else "\n\n")
        elif tag == "br":
            self.out.append("\n")
        elif tag == "tr":
            self.out.append("\n| ")
        elif tag == "a" and a.get("href") and not self.head:  # headings stay plain text: gnosis titles come from them
            self.href.append(a["href"])
            self.out.append("[")
        elif tag == "a":
            self.href.append(None)

    def handle_endtag(self, tag):
        if self.skip:
            self.skip -= 1
            return
        if tag == "pre":
            # code that holds its own fences (airflow doc_md docstrings) needs a longer outer fence
            body = "".join(self.out[self.pre + 1:])
            fence = "`" * max([3] + [len(r) + 1 for r in re.findall(r"(?m)^\s*(`{3,})", body)])
            self.out[self.pre] = f"\n\n{fence}\n"
            self.pre = False
            self.out.append(f"\n{fence}\n\n")
        elif tag in ("ul", "ol") and self.lists:
            self.lists.pop()
        elif tag in ("td", "th"):
            self.cell = False
            self.out.append(" | ")
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.head = False
        elif tag == "a" and self.href:
            h = self.href.pop()
            if h:
                self.out.append(f"]({h})")

    def handle_data(self, d):
        if self.skip:
            return
        self.out.append(d if self.pre is not False else re.sub(r"\s+", " ", d))

    def text(self):
        t = "".join(self.out)
        t = re.sub(r"\[\s*\]\([^)]*\)", "", t)
        t = re.sub(r"(?m)^(\s*(?:- |1\. ))\n+", r"\1", t)
        # literal [[x]] in prose (python re, typing, citations) would read as a wikilink: space the brackets apart
        return "\n".join(l if inside else l.replace("[[", "[ [").replace("]]", "] ]")
                         for l, inside, _ in fenced(t.split("\n")))


def drop_before_h1(text):
    """Drop text before the first H1 outside fences; no such H1 (git man pages) keeps the text whole."""
    lines = text.split("\n")
    for i, (l, inside, _) in enumerate(fenced(lines)):
        if not inside and l.startswith("# "):
            return "\n".join(lines[i:])
    return text


def fetch_sphinx(src, so):
    """Explicit page list only. Body = first section after div.body up to div.pager."""
    pages, errs, ver = {}, [], None
    for u in src["pages"]:
        try:
            h = get(u)
        except Exception as e:
            h = None
            errs.append((url_key(u), f"{u}: {e}"))
            continue
        if h is None:
            errs.append((url_key(u), f"{u}: 404 not found (page moved? update its URL in sources.json)"))
            continue
        m = re.search(src.get("body_re", r'<div class="body"[^>]*>(.*?)(?:<div class="pager"|<div class="clearer")'), h or "", re.S)
        if not m:
            errs.append((url_key(u), f"{u}: no div.body/div.pager found"))
            continue
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        v = re.search(r"([\d.]+) [Dd]ocumentation", t.group(1)) if t else None
        ver = ver or (v.group(1) if v else None)
        sp = Sphinx()
        sp.feed(re.sub(r'<div id="search-modal".*?</div>\s*</div>\s*</div>\s*</div>', "", m.group(1), flags=re.S))
        t = drop_before_h1(sp.text())  # AWS: [ aws . svc ] breadcrumb precedes the H1
        pages[url_key(u).removeprefix("docs/")] = (u, clean(t))
        time.sleep(DELAY)
    label = f"{src['version_label']} {ver}" if ver else f"{src['version_label']} Needs verification"
    return {"version": f"{label} {TODAY}"}, pages, errs


def fetch_snapshot(src, so):
    """Committed pre-scraped markdown in snapshots/<name>/<slug>.md (site not fetchable from CI). slug 'index' -> base_url, '--' in slug -> '/'."""
    d = f"{ROOT}/snapshots/{src['name']}"
    pages = {}
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".md"):
            slug = f[:-3]
            u = src["base_url"] if slug == "index" else f"{src['base_url'].rstrip('/')}/{slug.replace('--', '/')}"
            with open(f"{d}/{f}", encoding="utf-8") as fh:
                pages[slug] = (u, clean(fh.read()))
    if not pages:
        raise RuntimeError(f"no snapshot pages in {d}")
    return {"version": f"{src['version_label']} {src.get('snapshot_date', TODAY)}"}, pages, []


METHODS = ("get", "put", "post", "patch", "delete", "head", "options", "trace")
API_DEPTH = 4    # nested schema levels rendered as fields; deeper levels show the type name only
ENUM_MAX = 40    # enum values listed inline before "+N more"


class OpenAPI:
    """OpenAPI 3.x JSON -> markdown pages: one per tag (key = tag slug, untagged -> "other") plus "overview"
    (info, servers, auth schemes). Per operation: H2 "METHOD path", then H3 parameters, request body, responses.
    $ref resolved recursively, API_DEPTH cap, cycle guard; a named schema is expanded once per operation."""

    def __init__(self, spec):
        self.spec, self.errors = spec, set()  # errors: named schemas of 4xx/5xx bodies, expanded on the overview page

    def ref(self, x):
        """follow $ref chains -> (object, last ref name or None)"""
        name, hops = None, 0
        while isinstance(x, dict) and "$ref" in x and hops < 20:
            name, hops = x["$ref"].rsplit("/", 1)[-1], hops + 1
            node = self.spec
            for part in x["$ref"].lstrip("#/").split("/"):
                node = node.get(part.replace("~1", "/").replace("~0", "~"), {}) if isinstance(node, dict) else {}
            x = node
        return (x if isinstance(x, dict) else {}), name

    @staticmethod
    def one_line(t):
        return re.sub(r"\s+", " ", str(t or "")).strip()

    @staticmethod
    def prose(t):
        """multi-line description as body text: headings inside it become plain lines (one H1, H2 = operation)"""
        return "\n".join(re.sub(r"^\s{0,3}#{1,6}\s+", "", l) for l in str(t or "").strip().split("\n"))

    def tname(self, s):
        s, name = self.ref(s)
        if name:
            return name
        for k in ("oneOf", "anyOf"):
            if s.get(k):
                return "one of: " + ", ".join(self.tname(v) for v in s[k])
        if s.get("allOf"):
            return " and ".join(self.tname(v) for v in s["allOf"])
        t = s.get("type")
        t = [x for x in t if x != "null"] + (["null"] if "null" in t else []) if isinstance(t, list) else ([t] if t else [])
        if "array" in t:
            t[t.index("array")] = "array of " + self.tname(s.get("items", {}))
        if not t and ("const" in s or s.get("enum")):  # untyped const/enum: type of the value
            v = s["const"] if "const" in s else s["enum"][0]
            t = [{str: "string", bool: "boolean", int: "integer", float: "number"}.get(type(v), "any")]
        if not t:
            t = ["object"] if s.get("properties") else ["any"]
        out = " or ".join(t)
        if s.get("format"):
            out += f" ({s['format']})"
        if isinstance(s.get("additionalProperties"), dict):
            out += f", map of string to {self.tname(s['additionalProperties'])}"
        if s.get("nullable"):
            out += ", nullable"
        return out

    def facts(self, s):
        """enum, const, default, deprecated as short text"""
        s, _ = self.ref(s)
        out = []
        if "const" in s:
            out.append(f"Value: {json.dumps(s['const'])}")
        if s.get("enum"):
            vals = [str(v) for v in s["enum"]]
            more = f" (+{len(vals) - ENUM_MAX} more)" if len(vals) > ENUM_MAX else ""
            out.append("One of: " + ", ".join(vals[:ENUM_MAX]) + more)
        if "default" in s:
            out.append(f"Default: {json.dumps(s['default'])}")
        if s.get("deprecated"):
            out.append("Deprecated")
        return out

    def props(self, s):
        """(properties, required) of an object schema, allOf parts merged"""
        s, _ = self.ref(s)
        props, req = dict(s.get("properties") or {}), set(s.get("required") or [])
        for part in s.get("allOf") or []:
            p, r = self.props(part)
            props.update(p)
            req |= r
        return props, req

    def fields(self, s, depth, stack, done, ind=""):
        """indented field list of an object (or array of objects / oneOf variants)"""
        s, name = self.ref(s)
        if depth >= API_DEPTH:
            return []
        if name:
            if name in stack:
                return [f"{ind}- (recursive: {name})"]
            if name in done:
                return [f"{ind}- (fields of {name} listed above)"]
            done.add(name)
            stack = stack | {name}
        if s.get("type") == "array" or "array" in (s.get("type") or []):
            return self.fields(s.get("items", {}), depth, stack, done, ind)
        out = []
        props, req = self.props(s)
        for k, v in props.items():
            d = self.one_line(self.ref(v)[0].get("description") or v.get("description"))
            bits = [self.tname(v)] + (["required"] if k in req else [])
            out.append(f"{ind}- {k}: {', '.join(bits)}" + (f". {d}" if d else "") +
                       "".join(f". {f}" for f in self.facts(v)))
            out += self.fields(v, depth + 1, stack, done, ind + "  ")
        for k in ("oneOf", "anyOf"):
            for i, v in enumerate(s.get(k) or []):
                sub = self.fields(v, depth + 1, stack, done, ind + "  ")
                vd = self.one_line(self.ref(v)[0].get("description"))
                if sub or vd:
                    out.append(f"{ind}- variant {i + 1}: {self.tname(v)}" + (f". {vd}" if vd else ""))
                    out += sub
        ap = s.get("additionalProperties")
        if isinstance(ap, dict) and not props:
            out += self.fields(ap, depth, stack, done, ind)
        return out

    @staticmethod
    def example(media):
        ex = media.get("example")
        if ex is None and media.get("examples"):
            first = next(iter(media["examples"].values()))
            ex = first.get("value") if isinstance(first, dict) else None
        if ex is None:
            return []
        t = json.dumps(ex, indent=2, ensure_ascii=False)
        return ["", "Example:", "", "```json", t, "```"] if len(t) <= 1500 else []

    def body(self, content, stack, done):
        """content map -> lines, content types with the same schema grouped"""
        groups = {}
        for ct, media in (content or {}).items():
            groups.setdefault(json.dumps(media.get("schema", {}), sort_keys=True), []).append((ct, media))
        out = []
        for items in groups.values():
            schema = items[0][1].get("schema", {})
            out.append(f"Content type: {', '.join(ct for ct, _ in items)}. Schema: {self.tname(schema)}"
                       + "".join(f". {f}" for f in self.facts(schema)))
            sd = self.one_line(self.ref(schema)[0].get("description"))
            if sd:
                out.append(sd)
            f = self.fields(schema, 0, stack, done)
            out += ([""] + f) if f else []
            out += self.example(items[0][1])
        return out

    def operation(self, path, method, op, path_params):
        head = f"{method.upper()} {path}"
        out = [f"## {head}", ""]
        if op.get("summary"):
            out += [self.one_line(op["summary"]), ""]
        if op.get("description"):
            out += [self.prose(op["description"]), ""]
        info = []
        if op.get("operationId"):
            info.append(f"Operation ID: {op['operationId']}")
        sec = op.get("security", self.spec.get("security"))
        if sec is not None:
            info.append("Auth: " + (" or ".join(" + ".join(r) or "none" for r in sec) if sec else "none"))
        if op.get("deprecated"):
            info.append("Deprecated")
        if info:
            out += [". ".join(info) + ".", ""]
        params = {}
        for p in path_params + (op.get("parameters") or []):
            p, _ = self.ref(p)
            params[(p.get("name"), p.get("in"))] = p
        if params:
            out += [f"### {head}: parameters", "", "| Name | In | Required | Type | Description |", "|---|---|---|---|---|"]
            for p in params.values():
                d = " ".join([self.one_line(p.get("description"))] + self.facts(p.get("schema", {}))).strip()
                cell = lambda x: str(x).replace("|", "\\|")
                out.append(f"| {cell(p.get('name'))} | {p.get('in')} | {'yes' if p.get('required') else 'no'} | "
                           f"{cell(self.tname(p.get('schema', {})))} | {cell(d)} |")
            out.append("")
        done = set()
        rb, _ = self.ref(op.get("requestBody") or {})
        if rb:
            out += [f"### {head}: request body", ""]
            if rb.get("description"):
                out += [self.one_line(rb["description"]), ""]
            out += [f"Required: {'yes' if rb.get('required') else 'no'}.", ""] + self.body(rb.get("content"), frozenset(), done) + [""]
        if op.get("responses"):
            out += [f"### {head}: responses", ""]
            for code in sorted(op["responses"], key=str):
                r, _ = self.ref(op["responses"][code])
                line = f"Response {code}: {self.one_line(r.get('description')) or 'no description'}"
                if r.get("headers"):
                    line += ". Headers: " + ", ".join(sorted(r["headers"]))
                content = r.get("content") or {}
                # error bodies whose schema is a plain $ref: name only, fields once on the overview page.
                # Inline and oneOf/anyOf error schemas cannot be expanded there, so they render below like any body.
                if str(code)[0] in "45" and content and all("$ref" in (m.get("schema") or {}) for m in content.values()):
                    names = sorted({self.tname(m["schema"]) for m in content.values()})
                    self.errors |= {m["schema"]["$ref"] for m in content.values()}
                    line += f". Schema: {', '.join(names)}"
                    out += [line, ""]
                    continue
                out += [line, ""]
                b = self.body(r.get("content"), frozenset(), done)
                out += (b + [""]) if b else []
        return out

    def overview(self):
        info = self.spec.get("info", {})
        out = [f"# {info.get('title', 'API')} overview", "", f"OpenAPI {self.spec.get('openapi', '')}, API version {info.get('version', 'Needs verification')}.", ""]
        if info.get("description"):
            out += [self.prose(info["description"]), ""]
        if self.spec.get("servers"):
            out += ["## Servers", ""] + [f"- {s.get('url')}" + (f": {self.one_line(s.get('description'))}" if s.get("description") else "")
                                        for s in self.spec["servers"]] + [""]
        schemes = self.spec.get("components", {}).get("securitySchemes", {})
        if schemes:
            out += ["## Authentication schemes", ""]
            for k, s in schemes.items():
                where = f"header {s['name']}" if s.get("in") == "header" else (f"{s.get('in')} {s.get('name')}" if s.get("in") else s.get("scheme", ""))
                out += [f"### {k}", "", f"Type: {s.get('type')}, {where}.", "", self.prose(s.get("description")), ""]
        errs = sorted((x for x in self.errors if x), key=lambda r: r.rsplit("/", 1)[-1])
        if errs:
            out += ["## Error response schemas", "", "4xx and 5xx responses on the tag pages name one of these schemas.", ""]
            for e in errs:
                schema = {"$ref": e}
                d = self.one_line(self.ref(schema)[0].get("description"))
                out += [f"### {e.rsplit('/', 1)[-1]}", ""] + ([d, ""] if d else []) + self.fields(schema, 0, frozenset(), set()) + [""]
        if self.spec.get("tags"):
            out += ["## Tags", ""] + [f"- {t['name']}: {self.one_line(t.get('description'))}" for t in self.spec["tags"]] + [""]
        return "\n".join(out)

    def pages(self):
        """{key: markdown}"""
        tags = {t["name"]: t for t in self.spec.get("tags", [])}
        by = {}
        for path in sorted(self.spec.get("paths", {})):
            item = self.spec["paths"][path]
            for m in METHODS:  # fixed method order
                if isinstance(item.get(m), dict):
                    for t in item[m].get("tags") or ["other"]:  # an operation with 2 tags is listed on both pages
                        by.setdefault(t, []).append((path, m, item[m], item.get("parameters") or []))
        out = {}
        for t, ops in sorted(by.items(), key=lambda x: slugify(x[0])):
            lines = [f"# {t}", ""]
            if tags.get(t, {}).get("description"):
                lines += [self.prose(tags[t]["description"]), ""]
            lines += [f"Operations: {len(ops)}.", ""]
            for path, m, op, pp in ops:
                lines += self.operation(path, m, op, pp)
            out[slugify(t) or "other"] = "\n".join(lines)
        out["overview"] = self.overview()  # last: lists the error schemas the tag pages named
        return out


def fetch_openapi(src, so):
    """OpenAPI 3.x JSON spec -> one page per tag. Version = spec info.version, never in paths."""
    raw = get(src["spec"])
    if not raw:
        raise RuntimeError("spec fetch failed or empty")
    spec = json.loads(raw)
    pages = {k: (f"{src['spec']}#{k}", clean(t)) for k, t in OpenAPI(spec).pages().items()}
    ver = spec.get("info", {}).get("version") or "Needs verification"
    return {"version": f"{src['version_label']} {ver} {TODAY}"}, pages, []


ADAPTERS = {"llms": fetch_llms, "github_docs": fetch_git, "pypi_readme": fetch_pypi, "sphinx_html": fetch_sphinx,
            "local_snapshot": fetch_snapshot, "openapi": fetch_openapi}


# ---------- state ----------
def load_state():
    try:
        with open(STATE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {"sources": {}}


def save_state(st):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE, "w") as f:
        json.dump(st, f, indent=1, sort_keys=True)


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def sources(only):
    names = only.split(",") if only else None  # --source a,b
    with open(CFG) as f:
        for s in json.load(f)["sources"]:
            if s.get("enabled", True) and (not names or s["name"] in names):
                yield s


def rm(path):
    if os.path.exists(path):
        os.remove(path)
        d = os.path.dirname(path)
        while d.startswith(LIB) and d != LIB and not os.listdir(d):
            os.rmdir(d)
            d = os.path.dirname(d)


# ---------- sync ----------
def sync(dry, only=None, full=False):
    """full: refetch every source and rebuild every page (raw/ is not in git, so CI starts with it empty)."""
    st, rep = load_state(), {}
    for src in sources(only):
        name = src["name"]
        so = st["sources"].setdefault(name, {"pages": {}})
        refill = not full and so["pages"] and not os.path.isdir(f"{LIB}/{name}")  # library folder gone or never built: rebuild this source
        try:
            meta, pages, errs = ADAPTERS[src["type"]](src, {} if full or refill else so)
        except Exception as e:
            rep[name] = {"error": str(e)}
            continue
        if pages is None:
            rep[name] = {"unchanged": meta["version"]}
            if not dry:
                so["checked"] = TODAY
            continue
        salt = meta.get("salt", "")
        h = {k: sha(salt + t) for k, (_, t) in pages.items()}
        old, failed = so["pages"], {k for k, _ in errs}
        add = sorted(k for k in h if k not in old)
        chg = sorted(k for k in h if k in old and old[k]["sha256"] != h[k])
        rem = sorted(k for k in old if k not in h and k not in failed)
        if errs and src.get("follow_links"):  # a failed page hides the links it holds: nothing missing counts as removed
            rem = []
        r = {"added": add, "changed": chg, "removed": rem, "errors": [m for _, m in errs]}
        if len(rem) > max(5, len(old) // 2):  # data-loss guard: index probably broke
            r["errors"].append(f"mass removal blocked: {len(rem)} of {len(old)} pages")
            r["removed"], rem = [], []
        rep[name] = r
        if dry:
            continue
        for k in add + chg:
            write(f"{RAW}/{name}/{k}.md", pages[k][1])
            o = old.get(k, {})
            old[k] = {"url": pages[k][0], "sha256": h[k], "built": "", "version": meta["version"],
                      "outputs": o.get("outputs", [])}
        for k in h:  # full: unchanged pages get raw rewritten and a rebuild, manifest entry otherwise kept (no churn)
            if (full or refill) and k not in add and k not in chg:
                write(f"{RAW}/{name}/{k}.md", pages[k][1])
                old[k]["built"] = ""
        for k in rem:
            for o in old[k].get("outputs", []):
                rm(f"{LIB}/{o['path']}")
                st.setdefault("dead", {})[f"by-subject/{o['path']}"] = old[k]["url"]  # inbound links fixed after build
            if k.casefold() not in {x.casefold() for x in h}:  # case-only rename (readme -> README) is one file on Windows and macOS
                rm(f"{RAW}/{name}/{k}.md")
            del old[k]
        so["version"], so["head"], so["checked"] = meta["version"], meta.get("head", ""), TODAY
        if add or chg or rem or not so.get("changed"):  # first record = first seen
            so["changed"] = TODAY
        save_state(st)
    if not dry:
        save_state(st)  # unchanged sources only set "checked"; persist it
    return rep


# ---------- chunking (fence-aware H2/H3 packer) ----------
def split_fence(text, rx):
    blocks, head, cur = [], None, []
    for line, inside, _ in fenced(text.split("\n")):
        if not inside and rx.match(line):
            blocks.append((head, "\n".join(cur).strip("\n")))
            head, cur = line, []
        else:
            cur.append(line)
    blocks.append((head, "\n".join(cur).strip("\n")))
    return blocks


def btext(h, b):
    return "\n\n".join(p for p in (h, b) if p).strip() + "\n"


def expand(h, b):
    if len(btext(h, b)) <= CHUNK:
        return [(h, b)]
    sub = split_fence(b, re.compile(r"^### "))
    if len(sub) <= 1:
        return [(h, b)]
    out = [(h, sub[0][1])] if sub[0][1] else []
    return out + [(x.replace("### ", "## ", 1), y) for x, y in sub[1:]]


def split_lines(p):
    """One paragraph over MAX (usually a table): cut at line boundaries, repeat table header."""
    lines = p.split("\n")
    head = lines[:2] if lines[0].lstrip().startswith("|") else []
    out, buf, open_ = [], list(head), False
    for l, _, open_after in fenced(lines[len(head):]):
        if not open_ and len(buf) > len(head) and len("\n".join(buf + [l])) > CHUNK:
            out.append("\n".join(buf))
            buf = list(head)
        buf.append(l)
        open_ = open_after  # never cut inside a fence
    return out + ["\n".join(buf)]


def shatter(h, b, title=""):
    """Fallback for blocks still over MAX after H3 promotion: split at blank lines outside fences."""
    if len(btext(h, b)) <= CHUNK:
        return [(h, b)]
    paras, cur = [], []
    for line, inside, _ in fenced(b.split("\n")):
        cur.append(line)
        if not inside and not line.strip():
            paras.append("\n".join(cur).strip("\n"))
            cur = []
    paras.append("\n".join(cur).strip("\n"))
    flat = []
    for q in paras:
        if q and len(q) > CHUNK:
            flat += split_lines(q)
        elif q:
            flat.append(q)
    out, buf = [], []
    for q in flat:  # ponytail: a single fenced block over MAX stays whole, validate.py warns
        if buf and len("\n\n".join(buf + [q])) > CHUNK:
            out.append("\n\n".join(buf))
            buf = []
        buf.append(q)
    out.append("\n\n".join(buf))
    return [(h if i == 0 else (f"{h} (cont. {i})" if h else f"## {title} (continued {i})"), x) for i, x in enumerate(out)]


def pack(blocks):
    chunks, cur, n = [], [], 0
    for h, b in blocks:
        t = btext(h, b)
        if cur and n + len(t) > MAX:
            chunks.append(cur)
            cur, n = [], 0
        cur.append((h, b))
        n += len(t)
    return chunks + ([cur] if cur else [])


def fm(title, category, tags, url, version, task, rel):
    j = lambda x: json.dumps(x, ensure_ascii=False)
    return (f"---\ntitle: {j(title)}\ncategory: {category}\naudience: agent\ntags: {j(tags)}\n"
            f"source_url: {url}\nlast_reviewed: {TODAY}\nverified_against: {j(version)}\n"
            f"task: {j(task)}\nrelates_to:{''.join(chr(10) + '  - ' + x for x in rel)}\n---\n\n")  # gnosis: YAML list of root-relative paths, no JSON array


LABELED = {"note": "Note", "warning": "Warning", "tip": "Tip", "info": "Info", "check": "Check", "danger": "Danger", "callout": "Note"}
TAG_LINE = re.compile(r"^\s*<(/?)([A-Z][A-Za-z]*)\b([^>]*?)/?>\s*$")      # whole line is one JSX tag (Mintlify)
TAG_ONE = re.compile(r"^\s*<([A-Z][A-Za-z]*)>(.+)</\1>\s*$")               # <Note>text</Note>
SHORTCODE = re.compile(r"^\s*\{\{[<%].*[>%]\}\}\s*$")                       # hugo {{< details >}}
RULE = re.compile(r"^\s*(\*{3,}|-{3,}|_{3,})\s*$")
IMG_ONLY = re.compile(r"^\s*(\[?!\[[^\]]*\]\([^)]*\)\]?(\([^)]*\))?\s*)+$")  # badge and image-only lines
FOOTER = re.compile(r"^(this documentation is built and hosted on \[mintlify\]|was this (page|article) helpful\??$|edit this page\b|suggest edits\b)", re.I)
TOC_HEAD = re.compile(r"^#{1,6}\s*(table of contents|contents|on this page|toc)\s*$", re.I)
TOC_CTX = re.compile(r"^(#{1,6}\s*)?(table of contents|contents|on this page|in this (page|article|section)|toc)\s*:?\s*$", re.I)
IMG = re.compile(r"!\[([^\]]*)\]\(([^)]*)\)")
BADGE = re.compile(r"shields\.io|badge|badgen|codecov|coveralls|travis-ci|circleci|/workflows/", re.I)
TOC_ITEM = re.compile(r"^\s*([-*+]|\d+\.)\s+\[[^\]]+\]\(#[^)]+\)\s*$")
TOC_TAG = re.compile(r"^\s*(\[\[_?TOC_?\]\]|\{:toc\}|-\s+TOC)\s*$", re.I)


def strip_boilerplate(text):
    """Retrieval cleanup, outside fences only: nav/footer/toc/rules/shortcodes/JSX wrappers/badges.
    Content inside callouts, tabs, accordions and history blocks is kept; wrapper tags go, titles and Note/Warning labels stay.
    ponytail: whole-line patterns only. Inline HTML and multi-line tags survive; validate does not check for them."""
    rows = list(fenced(text.split("\n")))
    out, i = [], 0
    while i < len(rows):
        l, inside, _ = rows[i]
        i += 1
        if inside:
            out.append(l)
            continue
        if TOC_ITEM.match(l):  # in-page anchor list of 3+ items = table of contents
            j = i
            while j < len(rows) and not rows[j][1] and (TOC_ITEM.match(rows[j][0]) or not rows[j][0].strip()):
                j += 1
            prev = next((x for x in reversed(out) if x.strip()), "")
            # only with TOC context: GitLab has anchor lists that are content (supported values, badge types)
            if sum(1 for r in rows[i - 1:j] if TOC_ITEM.match(r[0])) >= 3 and TOC_CTX.match(prev.strip()):
                while out and not out[-1].strip():
                    out.pop()
                out.pop()  # the TOC heading or lead-in line
                i = j
                continue
        if IMG_ONLY.match(l):  # badges go, content images keep their alt text
            alts = [a for a, src in IMG.findall(l) if a.strip() and not BADGE.search(src)]
            if alts:
                out.append(" ".join(alts))
            continue
        if SHORTCODE.match(l):  # {{< tab title="X" >}}: wrapper goes, title stays as a plain line
            t = re.search(r'title="([^"]*)"', l)
            if t and not re.match(r"\s*\{\{[<%]\s*/", l):
                out += ["", t.group(1) + ":", ""]
            continue
        if TOC_TAG.match(l) or FOOTER.match(l.strip()) or RULE.match(l):
            continue
        m = TAG_ONE.match(l)
        if m:
            lab = LABELED.get(m.group(1).lower())
            out.append(f"{lab}: {m.group(2).strip()}" if lab else m.group(2).strip())
            continue
        m = TAG_LINE.match(l)
        if m:
            if not m.group(1):  # opening tag: keep its title or label as a plain line
                title = re.search(r'title="([^"]*)"', m.group(3))
                lab = title.group(1) if title else LABELED.get(m.group(2).lower())
                if lab:
                    out += ["", lab + ":" if not title or m.group(2) == "Tab" else lab, ""]
            continue
        l = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", l)  # inline image -> alt text
        if "{{" in l:  # inline hugo shortcodes: yes/no cells become words, icons and the rest go
            l = re.sub(r"\{\{<\s*(yes|no)\s*>\}\}", lambda m: m.group(1).capitalize(), l, flags=re.I)
            l = re.sub(r"\{\{[<%][^}]*[>%]\}\}", "", l)
            l = re.sub(r"\(\s*\)|\s+(?=[.,)])", "", l)
            l = re.sub(r"(?<=\S)  +", " ", l)
        out.append(l)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


def plain(text):
    """Vault rule: no bold, no inline backticks. Fenced blocks untouched. Bold may span lines inside a paragraph.
    ponytail: regex pass, an inline span holding ** or a stray single backtick can slip through; validate.py catches it."""
    def fix(t):
        # code spans are matched first and kept, so a ** inside one (`john****.com`) never pairs with a real bold marker
        t = re.sub(r"(`{1,2}[^`\n]+?`{1,2})|\*\*(?=\S)((?:(?!\*\*|\n[ \t]*\n).)+?)\*\*",
                   lambda m: m.group(1) or m.group(2), t, flags=re.S)
        # literal [[x]] outside code spans (raw <code> tags in vscode-api) would read as a wikilink: space the brackets apart
        t = re.sub(r"(`{1,2}[^`\n]+?`{1,2})|\[\[|\]\]", lambda m: m.group(1) or ("[ [" if m.group(0) == "[[" else "] ]"), t)
        # keep spans holding [[ ]] or **: bare, gnosis would auto-link [[x]] as a wikilink and ** (globs like /v1/**) reads as bold
        return re.sub(r"`{1,2}([^`\n]+?)`{1,2}",
                      lambda m: m.group(0) if "[[" in m.group(1) or "**" in m.group(1) else m.group(1), t)
    out, buf = [], []
    for l, inside, _ in fenced(text.split("\n")):
        if inside:
            out += fix("\n".join(buf)).split("\n") if buf else []
            buf = []
            out.append(l)
        else:
            buf.append(l)
    out += fix("\n".join(buf)).split("\n") if buf else []
    return "\n".join(out)


def close_fence(text):
    """Source pages sometimes open a code fence and never close it. Close it at page end, with the same
    marker, so the page splits and validates instead of failing the whole library sync."""
    lines, mark = text.split("\n"), None
    for l, _, open_after in fenced(lines):
        if open_after and mark is None:
            mark = re.match(r"\s*(`{3,}|~{3,})", l).group(1)
        elif not open_after:
            mark = None
    return text if mark is None else text.rstrip("\n") + "\n" + mark + "\n"


def write_page(name, key, p, text):
    text = close_fence(plain(strip_boilerplate(text)))
    m = re.match(r"#\s+(.+)", text)
    title = re.sub(r"[`*]", "", LINK.sub(r"\1", m.group(1))).strip() if m else f"{name} {key}"
    blocks = split_fence(text, re.compile(r"^## "))
    blocks[0] = (blocks[0][0], re.sub(r"\A#\s+[^\n]*\n*", "", blocks[0][1]))  # H1 re-added per file below
    expanded = [x for h, b in blocks[1:] for x in expand(h, b)]
    flat = [y for h, b in [blocks[0]] + expanded for y in shatter(h, b, title)]
    chunks = pack([x for x in flat if x[0] or x[1].strip()])
    base, cat = outname(name, key)
    names = [base if i == 0 else f"{base}-{i + 1}" for i in range(len(chunks))]
    skip = {i for i, ch in enumerate(chunks) if len("\n".join(btext(h, b) for h, b in ch).strip() + "\n") + len(title) < 48}
    names = [n for i, n in enumerate(names) if i not in skip]  # relates_to must only name files that get written
    chunks = [ch for i, ch in enumerate(chunks) if i not in skip]
    outs = []
    for i, ch in enumerate(chunks):
        # linked heading (## [Mem0](url)): label only, a link in title/task would be rewritten in the body but not the frontmatter
        heading = LINK.sub(r"\1", re.sub(r"^#+\s*", "", ch[0][0])) if ch[0][0] else f"part {i + 1}"
        t = title if i == 0 else f"{title}: {heading}"[:120]
        task = f"Use {t}."
        # gnosis drops source_url/verified_against/last_reviewed/task from frontmatter, so mirror them in the body
        meta = f"> Source: {p['url']} · Verified against: {p['version']} · Last reviewed: {TODAY} · Task: {task}"
        body = "\n".join(btext(h, b) for h, b in ch).strip() + "\n"
        if len(body) + len(title) < 48:  # gnosis skip-rule (50 chars), stub pages produce no file
            continue
        content = (fm(t, cat, [name], p["url"], p["version"], task, [f"by-subject/{name}/{cat}/{names[j]}.md" for j in sorted({0, i - 1, i + 1}) if 0 <= j < len(names) and j != i])
                   + f"# {title}\n\n{meta}\n\n" + body)
        rel = f"{name}/{cat}/{names[i]}.md"
        write(f"{LIB}/{rel}", content)
        outs.append({"path": rel, "title": t})
    return outs


# ---------- build ----------
LINK = re.compile(r"(?<!!)\[([^\]\n]*)\]\(([^)\s]+)\)")


def norm(url):
    u = urllib.parse.urlparse(url)  # www.x.dev and x.dev are one site (agent-memory.dev pages link without www)
    return u.netloc.lower().removeprefix("www.") + re.sub(r"(/_?index)?(\.mdx?|\.html)?/?$", "", u.path)


def link_map(st):
    """normalized source URL -> vault-root path of the page's first chunk"""
    return {norm(p["url"]): "by-subject/" + p["outputs"][0]["path"]
            for so in st["sources"].values() for p in so["pages"].values() if p.get("outputs")}


def rewrite_links(text, base, lm):
    """Crawled link to a page in the vault -> root-relative .md path (gnosis keys links on the stored path).
    Not in the vault -> absolute source URL (gnosis skips http targets). In-page anchors -> plain text.
    ponytail: links land on the page's first chunk, not the anchored section; sections are not mapped."""
    def one(m):
        label, href = m.groups()
        if href.startswith("#"):
            return label
        if re.match(r"[a-z][a-z0-9+.-]*:", href, re.I) and not href.lower().startswith(("http://", "https://")):
            return m.group(0)
        for b in (base, base.rstrip("/") + "/"):  # source-relative links assume a trailing-slash index page
            hit = lm.get(norm(urllib.parse.urljoin(b, href)))
            if hit:
                return f"[{label}]({hit})"
        return f"[{label}]({urllib.parse.urljoin(base, href)})"
    return "\n".join(l if inside else LINK.sub(one, l) for l, inside, _ in fenced(text.split("\n")))


def build(only=None):
    st, built, todo, added = load_state(), {}, [], False
    for src in sources(only):
        name = src["name"]
        so = st["sources"].get(name, {"pages": {}})
        for key, p in so["pages"].items():
            if p["built"] == p["sha256"]:
                continue
            with open(f"{RAW}/{name}/{key}.md", encoding="utf-8") as f:
                outs = write_page(name, key, p, f.read())
            keep = {o["path"] for o in outs}
            for o in p["outputs"]:
                if o["path"] not in keep:
                    rm(f"{LIB}/{o['path']}")
                    st.setdefault("dead", {})[f"by-subject/{o['path']}"] = p["url"]
            added = added or not p["outputs"]  # a page with no files before: links to it from unchanged pages are absolute
            p["outputs"], p["built"] = outs, p["sha256"]
            built[name] = built.get(name, 0) + 1
            todo.append(p)
    lm = link_map(st)  # after the loop: every page's outputs are known
    for p in todo:
        for o in p["outputs"]:
            f = f"{LIB}/{o['path']}"
            with open(f, encoding="utf-8") as fh:
                t = fh.read()
            head, sep, body = t.partition("\n---\n\n")
            write(f, head + sep + rewrite_links(body, p["url"], lm))
    if added:
        fix_new_links(lm)
    if st.get("dead"):
        fix_dead_links(st.pop("dead"))
    save_state(st)
    write_indexes(st, only)
    return built


def fix_dead_links(dead):
    """Unchanged pages keep links to outputs that sync/build just deleted. Point them at the source URL instead.
    A path that exists again (case-only rename, slug collision, rebuilt chunk) is live, not dead."""
    dead = {k: v for k, v in dead.items() if not os.path.exists(f"{LIB}/{k[len('by-subject/'):]}")}
    if not dead:
        return
    def one(m):
        label, href = m.groups()
        url = dead.get(href.split("#")[0])
        return f"[{label}]({url})" if url else m.group(0)
    for d, _, fs in os.walk(LIB):
        for fn in fs:
            if not fn.endswith(".md"):
                continue
            f = os.path.join(d, fn)
            with open(f, encoding="utf-8") as fh:
                t = fh.read()
            new = "\n".join(l if inside else LINK.sub(one, l) for l, inside, _ in fenced(t.split("\n")))
            if new != t:
                write(f, new)


def fix_new_links(lm):
    """Unchanged pages keep absolute URLs to pages that were not in the library when they were built.
    Point every absolute link whose page is now in the library at its vault-root path (any subject)."""
    def one(m):
        label, href = m.groups()
        hit = href.lower().startswith(("http://", "https://")) and lm.get(norm(href))
        return f"[{label}]({hit})" if hit else m.group(0)
    for d, _, fs in os.walk(LIB):
        for fn in fs:
            if not fn.endswith(".md"):
                continue
            f = os.path.join(d, fn)
            with open(f, encoding="utf-8") as fh:
                t = fh.read()
            new = "\n".join(l if inside else LINK.sub(one, l) for l, inside, _ in fenced(t.split("\n")))
            if new != t:
                write(f, new)


INDEX_MAX = 4096  # chars per index file; authoring rules cap index files at 4 KB


def write_index(path, title, cat, tags, url, ver, task, lines):
    """One line per target. Shards into index.md, index-2.md, ... so each file stays under INDEX_MAX."""
    d, shards, cur, n = os.path.dirname(path), [], [], 0
    for l in lines:
        if cur and n + len(l) + 1 > INDEX_MAX - 1000:  # 1000 = frontmatter, title, next-shard link
            shards.append(cur)
            cur, n = [], 0
        cur.append(l)
        n += len(l) + 1
    shards.append(cur)
    for f in os.listdir(d) if os.path.isdir(d) else []:  # stale shards from an earlier, longer run
        if re.fullmatch(r"index-\d+\.md", f):
            rm(f"{d}/{f}")
    for k, sh in enumerate(shards):
        fn = "index.md" if k == 0 else f"index-{k + 1}.md"
        t = title if k == 0 else f"{title} (part {k + 1})"
        nav = [f"- [{title} part {k + 2}](by-subject/{os.path.relpath(d, LIB)}/index-{k + 2}.md)"] if k + 1 < len(shards) else []  # chain: next shard only, so no file outgrows the cap
        body = f"# {t}\n\n" + "\n".join(sh + nav) + "\n"
        write(f"{d}/{fn}", fm(t, cat, tags, url, ver, task, []) + body)


def write_indexes(st, only=None):
    """Subject and category indexes plus _subject.json. The vault root index is per vault (build_vault.py)."""
    for src in sources(only):
        name, so = src["name"], st["sources"].get(src["name"], {"pages": {}})
        url = src.get("index") or src.get("spec") or src.get("repo") or f"https://pypi.org/project/{src.get('package', '')}/"
        ver = so.get("version", "unknown")
        cats = {}
        for p in so["pages"].values():
            for o in p["outputs"]:
                cats.setdefault(o["path"].split("/")[1], []).append(o)
        for cat, outs in cats.items():
            lines = [f"- [{o['title']}](by-subject/{o['path']})" for o in sorted(outs, key=lambda o: o["path"])]
            write_index(f"{LIB}/{name}/{cat}/index.md", f"{name} / {cat} index", cat, [name, "index"], url, ver,
                        f"Find the right {name} {cat} page.", lines)
        d = f"{LIB}/{name}"
        if os.path.isdir(d):  # drop index files of categories that no longer exist
            for c in os.listdir(d):
                if os.path.isdir(f"{d}/{c}") and c not in cats:
                    rm(f"{d}/{c}/index.md")
        if cats:
            lines = [f"- [{c}](by-subject/{name}/{c}/index.md): {len(o)} files" for c, o in sorted(cats.items())]
            write_index(f"{LIB}/{name}/index.md", f"{name} index", name, [name, "index"], url, ver,
                        f"Find the right {name} topic.", lines)
            files = sum(f.endswith(".md") for _, _, fs in os.walk(d) for f in fs)
            snap = src["type"] == "local_snapshot"
            meta = {"name": name, "type": src["type"], "source_url": src.get("base_url") if snap else url,
                    "source_version": ver, "capture": "snapshot" if snap else "crawled",
                    "snapshot_date": src.get("snapshot_date") if snap else None,
                    "last_checked": so.get("checked"), "last_changed": so.get("changed"),
                    "pages": len(so["pages"]), "files": files}
            write(f"{d}/_subject.json", json.dumps(meta, indent=1) + "\n")  # never shipped: build_vault copies .md only


# ---------- report ----------
def report(rep, built):
    out, changed = [f"# docs sync {TODAY}\n"], False
    for name, r in rep.items():
        out.append(f"## {name}")
        if "error" in r:
            out.append(f"- ERROR: {r['error']}\n")
            changed = True
            continue
        if "unchanged" in r:
            out.append(f"- unchanged at {r['unchanged']}\n")
            continue
        for k in ("added", "changed", "removed"):
            if r[k]:
                changed = True
                out.append(f"- {k}: {len(r[k])}")
                out += [f"  - {x}" for x in r[k][:30]] + ([f"  - ... +{len(r[k]) - 30} more"] if len(r[k]) > 30 else [])
        for e in r["errors"][:20]:
            changed = True
            out.append(f"- error: {e}")
        out.append(f"- pages rebuilt: {built.get(name, 0)}\n")
    return "\n".join(out), changed


if __name__ == "__main__":
    args = sys.argv[1:]
    cmd = args[0] if args else "all"
    only = args[args.index("--source") + 1] if "--source" in args else None
    rep, built = {}, {}
    if cmd in ("plan", "sync", "all"):
        rep = sync(cmd == "plan", only, "--full" in args)
    if cmd in ("build", "all"):
        built = build(only)
    if cmd == "relink":
        fix_new_links(link_map(load_state()))
    text, changed = report(rep, built)
    print(text)
    if changed and cmd in ("sync", "all"):
        write(f"{ROOT}/state/last-run.md", text + "\n")
