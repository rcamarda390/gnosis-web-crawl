---
title: "Ingest: ingest crawl <url> — web crawl"
category: skills
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/ingest/SKILL.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Ingest: ingest crawl <url> — web crawl."
relates_to:
  - by-subject/gnosis-mcp/skills/gnosis-mcp-skills-ingest-skill.md
---

# Ingest

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/skills/ingest/SKILL.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Ingest: ingest crawl <url> — web crawl.

## ingest crawl <url> — web crawl

Indexes a documentation website. Requires the [web] extra
(pip install 'gnosis-mcp[web]').

```bash
# Preferred — discover URLs from sitemap.xml
gnosis-mcp crawl https://docs.stripe.com --sitemap --embed

# No sitemap? BFS link crawl, one hop deep
gnosis-mcp crawl https://docs.example.com --depth 1 --embed

# Subset only
gnosis-mcp crawl https://docs.example.com --sitemap \
  --include "/docs/api/**" --exclude "*.pdf"

# Preview, don't fetch
gnosis-mcp crawl https://docs.example.com --dry-run
```

Other flags:

| Flag | Effect |
|---|---|
| --max-urls 5000 | Maximum URLs to crawl (default 5000) |
| --depth 2 | BFS link-crawl depth (default 1; ignored with --sitemap) |
| --force | Ignore the ETag / Last-Modified / hash cache |

Behaviour:

- Respects robots.txt. A same-host redirect on /robots.txt is
  treated as disallow (prevents spoofing).
- Caches ETag + Last-Modified + content hash at
  ~/.local/share/gnosis-mcp/crawl-cache.json — subsequent crawls
  issue conditional GETs and skip unchanged pages.
- Extracts markdown via trafilatura with a 30 s per-page timeout
  (GNOSIS_MCP_CRAWL_EXTRACT_TIMEOUT_S).

Vendor docs strategy: crawl them once, commit the indexed SQLite
to version control, and you have offline, searchable vendor docs
alongside your private docs. No Context7 subscription required.

## ingest reingest — full reset

Drop everything, reinitialise, reindex. Use when:

- You changed embedder (GNOSIS_MCP_EMBED_MODEL or _EMBED_DIM) —
  old vectors are now incompatible
- You want to force a clean baseline before a benchmark
- Schema drifted (rare, but init-db is idempotent so rerunning is safe)

```bash
gnosis-mcp init-db                        # ensure schema is current
gnosis-mcp ingest ./docs --embed --wipe   # delete everything + reingest
gnosis-mcp stats                           # confirm
```

## ingest prune <path> — dead-chunk cleanup

Standalone prune, independent of re-ingest.

```bash
# What would go
gnosis-mcp prune ./docs --dry-run

# Delete chunks for files no longer on disk under ./docs
gnosis-mcp prune ./docs

# Also drop crawled URLs (normally spared)
gnosis-mcp prune ./docs --include-crawled
```

Safer than --wipe because it only deletes rows whose original
file_path resolved as a local file under the given root AND is now
missing. Crawled URLs, git-history docs (git-history/*), and any
path outside the root are untouched unless you explicitly opt in.

## Watch mode (server-side auto-reingest)

Skip the manual re-run loop — the server can watch a folder and
re-ingest on file changes.

```bash
gnosis-mcp serve --watch ./docs --transport streamable-http --rest
```

Mtime polling + debounce. Works on every OS, no fsnotify dependency.
Ideal for docs-as-code repos where you push a doc and want it searchable
by your editor within a few seconds.

## Verify afterwards

Always run gnosis-mcp stats (or /gnosis:status stats) after a big
ingest to confirm:

- Doc count matches expectations
- Chunk count is sensible (~1-5 chunks per doc for ~2000-char chunk size)
- Embeddings coverage is 100 % if you used --embed
- No vec0 table errors

```
$ gnosis-mcp stats
Documents: 558
Chunks:    1,742
Embeddings: 1,742 / 1,742 (100.0 %)
Last access log entry: 2026-04-18 07:12 UTC
Backend: sqlite
```

## See also

- /gnosis:tune — chunk-size sweep on your own corpus
- /gnosis:status — connectivity + DB health
- /gnosis:search — query the index you just populated
- [config reference](https://gnosismcp.com/doc/docs/config) for every
  GNOSIS_MCP_* env var
- [CLI reference](https://gnosismcp.com/doc/docs/cli) for every flag
