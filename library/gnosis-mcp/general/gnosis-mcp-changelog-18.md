---
title: "Changelog: [0.10.11] - 2026-04-07"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.10.11] - 2026-04-07."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-17.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-19.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.10.11] - 2026-04-07.

## [0.10.11] - 2026-04-07

### Added

- get_context tool: Usage-weighted context loading — surfaces most-accessed documents for efficient session startup. Supports topic search enrichment, category filtering, and repository statistics.
- Access tracking: search_access_log table automatically records document access from search_docs (top 3 results) and get_doc. Fire-and-forget pattern, opt-out via GNOSIS_MCP_ACCESS_LOG=false.
- GET /api/context REST endpoint: Same functionality as the MCP tool, available when REST API is enabled.
- gnosis-mcp cleanup CLI command: Purge old access log entries (--days N, default 90).

## [0.10.10] - 2026-04-07

### Added

- Example agents for Claude Code: doc-explorer, doc-keeper, doc-reviewer, context-loader (agents/ directory)
- search_git_history section in search skill with --git flag
- Git history and web crawl sections in setup skill
- All optional install extras documented in setup skill ([embeddings], [web], [formats])

### Fixed

- Skills: updated tool count from 6 to 7 across all skills (search_git_history was missing)
- Search skill: corrected hybrid search note — SQLite also supports hybrid via sqlite-vec RRF
- Manage skill: added missing audience parameter to upsert_doc and update_metadata examples
- CLAUDE.md: corrected tool count from 6 to 7 in architecture diagram

### Changed

- Updated deps: mcp 1.27.0, onnxruntime 1.24.4, numpy 2.4.4, ruff 0.15.9

## [0.10.9] - 2026-04-07

### Fixed

- has_column() on PostgreSQL: switch from information_schema.columns to pg_catalog.pg_attribute — fixes upsert_doc NotNullViolationError on Supabase and other PostgreSQL deployments where role permissions filter information_schema visibility. This was the actual root cause of the content_hash bug that v0.10.8 attempted to fix.

## [0.10.8] - 2026-04-01

### Fixed

- upsert_doc MCP tool: compute content_hash (SHA-256) on insert, fixing NotNullViolationError on PostgreSQL deployments with NOT NULL constraint on content_hash column
- SQLite upsert_doc: same content_hash fix, with has_column() detection for backwards compatibility

## [0.10.7] - 2026-03-24

### Added

- Comparison table in README: gnosis-mcp vs Context7 vs Grounded Docs vs mcp-local-rag — feature-by-feature positioning
- Submitted to tolkonepiu/best-of-mcp-servers directory (knowledge-and-memory category)

## [0.10.6] - 2026-03-23

### Fixed

- MCP Registry publish pipeline: server.json transport field was an array (invalid) — changed to single object per schema. This fixes 17 consecutive CI failures since v0.7.3 and restores registry updates.

## [0.10.5] - 2026-03-23

### Added

- Always-on /health endpoint for HTTP transports (streamable-http, sse) — no longer requires --rest flag. Returns {"status": "ok", "version": "...", "transport": "..."}. Full REST API (/api/*) still requires --rest.

## [0.10.4] - 2026-03-22

### Added

- Transport guide in README: explains stdio vs HTTP tradeoffs, why stateful servers benefit from HTTP sharing, and how to configure multi-session setups

## [0.10.3] - 2026-02-23

### Fixed

- Custom search function disambiguation: add explicit NULL::vector cast for p_embedding parameter when no query embedding is provided, fixing AmbiguousFunctionError with PostgreSQL databases that have multiple overloaded search function signatures

## [0.10.2] - 2026-02-23

### Fixed

- CORS preflight now works when API key auth is enabled (middleware ordering fix: CORS outermost, auth innermost)
- Added test coverage for /api/docs/{path}/related endpoint
- Removed no-op TYPE_CHECKING block from rest.py
- --rest with stdio transport now logs a warning instead of silently ignoring

## [0.10.1] - 2026-02-23

### Changed

- Documentation: added REST API usage to README, llms.txt, llms-full.txt, CLAUDE.md
