---
title: "Changelog: [0.10.0] - 2026-02-23"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.10.0] - 2026-02-23."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-18.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-20.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.10.0] - 2026-02-23.

## [0.10.0] - 2026-02-23

### Added

- REST API: Native HTTP endpoints alongside MCP — GET /api/search, /api/docs/{path}, /api/docs/{path}/related, /api/categories, /health
- Enable via --rest flag on serve or GNOSIS_MCP_REST=true env var
- Optional CORS support via GNOSIS_MCP_CORS_ORIGINS (comma-separated origins or *)
- Optional API key auth via GNOSIS_MCP_API_KEY (Bearer token in Authorization header)
- create_rest_app() factory for standalone REST app
- create_combined_app() factory for MCP + REST on same port
- Hybrid search auto-embeds queries when local provider is configured

## [0.9.13] - 2026-02-23

### Added

- Search benchmark script: tests/bench/bench_search.py — automated QPS, latency percentiles, hit rate measurement
- Performance section in README: ~9,800 QPS (100 docs), ~3,500 QPS (500 docs), p50 under 0.25ms
- Performance data added to llms.txt and llms-full.txt
- Install size noted: ~23MB with [embeddings], ~5MB base
- Test count: 550+ tests, 10 eval cases (90% hit rate, 0.85 MRR)

## [0.9.12] - 2026-02-23

### Added

- Cross-file commit graph links: When a commit touches files A, B, C, their git-history docs now link to each other via relates_to
- _build_cross_file_links() pure function for computing shared-commit relationships
- Links created automatically after ingest-git completes, enriching get_related results

## [0.9.11] - 2026-02-23

### Added

- Git history eval cases: 5 new eval cases for commit messages, author emails, and file changes
- 4 sample git-history documents added to eval fixture (auth, db, tests, pyproject)
- Eval harness now covers 10 cases total: 90% hit rate, 0.85 MRR on sample corpus

## [0.9.10] - 2026-02-23

### Added

- search_git_history MCP tool: Dedicated tool for searching git commit history with post-filters
- Scoped to git-history category automatically — no need to pass category parameter
- Filters: author (name/email substring), since, until, file_path (path substring)
- Over-fetches 3x then post-filters for accurate author/file matching

## [0.9.9] - 2026-02-23

### Added

- --author filter for ingest-git: Filter commits by author name or email (e.g. --author Alice)
- --until filter for ingest-git: End date filter complementing existing --since (e.g. --until 2026-02-20)

## [0.9.8] - 2026-02-23

### Added

- Author email in git history: git log now captures %ae (author email) alongside %an (author name)
- Rendered markdown includes Author: Name <email> for better searchability
- GitCommit dataclass gains author_email field

## [0.9.7] - 2026-02-23

### Fixed

- Empty query handling: search() now validates input — empty/whitespace-only queries return empty list with warning log
- File path search fallback: When FTS5 returns 0 results and query contains / or ., falls back to file_path LIKE search
- search_docs MCP tool returns descriptive error for empty queries instead of silent empty result

## [0.9.6] - 2026-02-23

### Added

- --force flag for ingest-git: Re-ingest all files ignoring content hash, matching ingest --force behavior

## [0.9.5] - 2026-02-23

### Fixed

- RST include directive crash: _convert_rst() now disables file_insertion_enabled and raw_enabled in docutils settings
- RST files with .. include:: or .. raw:: directives no longer crash ingestion
- Added except Exception fallback that returns raw text with warning log on any docutils failure

## [0.9.4] - 2026-02-23

### Changed

- Title boosting in FTS5: bm25() now weights title column 10x over content column
- Searches matching a document's title rank significantly higher than content-only matches
- SQLite backend only (PostgreSQL uses ts_rank with different weight mechanism)

## [0.9.3] - 2026-02-23

### Added

- Contextual chunk headers: Embedding text now includes "Document: {path} | Section: {title}" prefix
- Embeddings capture hierarchical document context, improving retrieval accuracy for ambiguous queries
- contextual_header() pure function exported from embed.py
- get_pending_embeddings() now returns title and file_path alongside id and content
- Re-embed existing docs to benefit: gnosis-mcp embed --provider local
