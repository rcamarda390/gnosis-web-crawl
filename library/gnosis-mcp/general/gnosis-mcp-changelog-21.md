---
title: "Changelog: [0.8.1] - 2026-02-22"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.8.1] - 2026-02-22."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-20.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-22.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.8.1] - 2026-02-22.

## [0.8.1] - 2026-02-22

### Fixed

- extract_content() now runs trafilatura in a thread pool (run_in_executor) to avoid blocking the event loop during CPU-bound HTML extraction
- BFS discovery uses collections.deque instead of list.pop(0) — O(1) popleft vs O(n) shift
- Nested sitemap index detection simplified from fragile double-negative to len(nested) == len(all)
- Silent except: pass on link insertion replaced with log.debug() for troubleshootability

### Added

- --max-urls flag (default: 5000) caps discovered URLs to prevent runaway memory on large sitemaps

## [0.8.0] - 2026-02-22

### Added

- Web crawl for documentation sites: gnosis-mcp crawl <url> ingests docs from the web
- Sitemap.xml discovery (--sitemap) and BFS link crawling (--depth N)
- robots.txt compliance — respects Disallow rules automatically
- ETag/Last-Modified HTTP caching for incremental re-crawl (304 Not Modified)
- URL path filtering with --include and --exclude glob patterns
- Dry run mode (--dry-run) to discover URLs without fetching
- Force re-crawl (--force) ignoring cache and content hashes
- Post-crawl embedding (--embed) for hybrid semantic search
- Rate-limited concurrent fetching (5 concurrent, 0.2s delay by default)
- New optional dependency extra: pip install gnosis-mcp[web] (httpx + trafilatura)
- Crawl cache at ~/.local/share/gnosis-mcp/crawl-cache.json
- Crawled pages stored with URL as file_path, hostname as category

## [0.7.13] - 2026-02-20

### Fixed

- PostgreSQL multi-word search now uses OR (was AND) — parity with SQLite v0.7.9 fix
- Added content_hash column to PostgreSQL DDL for new installations

### Added

- E2E comparison test script for SQLite vs PostgreSQL backend parity
- 21 new unit tests: ingest_path, diff_path, links, highlights, config defaults, PG OR query
- Test suite now at 300+ tests

## [0.7.12] - 2026-02-20

### Added

- Optional RST support: pip install gnosis-mcp[rst] (docutils)
- Optional PDF support: pip install gnosis-mcp[pdf] (pypdf)
- Combined [formats] extra: pip install gnosis-mcp[formats]
- Dynamic extension detection: .rst and .pdf auto-enabled when deps installed

## [0.7.11] - 2026-02-20

### Added

- GitHub Releases: CI now creates GitHub releases with auto-generated notes
- Ingest progress: [1/N] counter in log output during file ingestion

## [0.7.10] - 2026-02-20

### Added

- CSV export format: gnosis-mcp export -f csv
- gnosis-mcp diff command: show new/modified/deleted files vs database state

## [0.7.9] - 2026-02-20

### Changed

- FTS5 multi-word search now uses OR instead of implicit AND for broader matching
- BM25 ranking still puts multi-match results first

## [0.7.8] - 2026-02-20

### Fixed

- GNOSIS_MCP_CHUNK_SIZE env var now passed to chunk_by_headings() (was parsed but ignored)

### Added

- --force flag for gnosis-mcp ingest to re-ingest unchanged files

## [0.7.7] - 2026-02-20

### Changed

- Replaced huggingface-hub dependency with stdlib urllib.request (~60 lines)
- Fixed CI release pipeline: combined auto-tag + publish into single publish.yml

### Removed

- huggingface-hub from [embeddings] extra (5 → 4 optional deps)

## [0.7.6] - 2026-02-20

### Added

- Multi-format ingestion: .txt, .ipynb, .toml, .csv, .json (stdlib only, zero extra deps)
- Each format auto-converted to markdown for chunking

## [0.7.5] - 2026-02-20

### Added

- Streamable HTTP transport (--transport streamable-http)
- GNOSIS_MCP_HOST and GNOSIS_MCP_PORT env vars
- --host and --port CLI flags for serve command

## [0.7.4] - 2026-02-20

### Changed

- Smart recursive chunking: splits by H2 → H3 → H4 → paragraphs
- Never splits inside fenced code blocks or tables

## [0.7.3] - 2026-02-20

### Added

- Frontmatter relates_to link extraction (comma-separated and YAML list)
- Links stored in documentation_links table, queryable via get_related

## [0.7.2] - 2026-02-20

### Added

- Search result highlighting: <mark> tags in FTS5 snippets (SQLite), ts_headline (PostgreSQL)

## [0.7.1] - 2026-02-20

### Added

- File watcher: --watch flag for gnosis-mcp serve auto-re-ingests on file changes
- Auto-embed on file change when local provider configured
