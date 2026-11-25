---
title: "Changelog: [0.9.2] - 2026-02-23"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.9.2] - 2026-02-23."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-19.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-21.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.9.2] - 2026-02-23.

## [0.9.2] - 2026-02-23

### Added

- Query logging: Every search_docs call logs query, mode (keyword/hybrid), result count, top result path, score, and category
- Search stats counters: In-memory _search_stats dict tracks total searches, misses (zero results), and search mode breakdown
- Enables search quality monitoring: watch for rising miss rate or declining scores

## [0.9.1] - 2026-02-23

### Added

- Search quality eval harness: tests/eval/ with Precision@K, MRR, and Hit Rate metrics
- JSON-driven test cases (tests/eval/cases.json) — add query-answer pairs to measure retrieval quality
- Baseline eval: 5 cases, 100% hit rate on sample docs
- Runs as part of pytest tests/eval/ -v — no extra dependencies

## [0.9.0] - 2026-02-23

### Added

- Git history ingestion: gnosis-mcp ingest-git <repo-path> converts commit history into searchable markdown documents
- Commit messages, authors, dates, and file associations parsed from git log via subprocess (zero new deps)
- One markdown document per file, each commit as an H2 section — flows through existing chunk/embed/search pipeline
- Stored as git-history/<file-path> with category git-history for scoped searches
- Auto-linking to source file paths via relates_to graph
- Content hashing for incremental re-ingest (skips files with unchanged history)
- CLI flags: --since, --max-commits, --include, --exclude, --dry-run, --embed, --merges
- New src/gnosis_mcp/parsers/ package for non-file ingest sources
- 48 new tests (pure function + integration with temp git repos)

## [0.8.4] - 2026-02-22

### Changed

- README restructure: funnel layout (hook → proof → features → install)
- Added before/after framing section ("Without a docs server" / "With Gnosis MCP")
- Replaced prose "Why use this" with scannable feature bullets
- Wrapped CLI reference, ingestion details, architecture in collapsible sections
- Added PyPI monthly downloads badge
- Improved tagline: "Turn your docs into a searchable knowledge base for AI agents"
- Trimmed visible content from 334 to 290 lines while preserving all information

## [0.8.3] - 2026-02-22

### Fixed

- README readability: rewrote intro sections, collapsed editor integrations
- Factual errors: transport values, DATABASE_URL naming, hybrid search scope
- llms.txt DATABASE_URL consistency

## [0.8.2] - 2026-02-22

### Fixed

- SECURITY: SSRF protection — blocks private/internal IPs (127.x, 10.x, 192.168.x, ::1, metadata endpoints) and checks redirect targets
- SECURITY: XML size limit (10 MB) in sitemap parser to prevent billion-laughs-style attacks
- SECURITY: Response size guard (50 MB) in fetch_page to prevent memory exhaustion
- SECURITY: Cache file written with 0o600 permissions (owner-only read/write)
- BUG: asyncio.CancelledError no longer swallowed in _crawl_single — properly re-raised (Python 3.11+ treats it as Exception subclass)
- BUG: save_cache moved to finally block — cache data preserved even on errors or cancellation
- Atomic cache writes using tempfile.mkstemp + os.replace — no corruption on crash
- asyncio.gather uses return_exceptions=True — single task failure no longer aborts all tasks
- robots.txt parsed once per crawl session (RobotFileParser reused), not re-parsed per URL
- Nested sitemap index fetches now run in parallel via asyncio.gather
- BFS discovery respects max_urls cap on queue size (prevents unbounded memory growth)
- Crawl depth clamped to max 10 in CrawlConfig.__post_init__
- Debug log on robots.txt fetch failure (was silent pass)

### Added

- CrawlAction StrEnum for type-safe action values (crawled, unchanged, skipped, error, blocked, dry-run)
- _is_private_host() SSRF protection function
- _parse_robots() for one-time robots.txt parsing
- TYPE_CHECKING annotations for httpx.AsyncClient, DocBackend, GnosisMcpConfig
- Counter usage in CLI cmd_crawl for cleaner action counting
- 30+ new tests: SSRF, CancelledError, depth clamping, atomic writes, cache permissions, BFS cap, StrEnum, oversized responses
