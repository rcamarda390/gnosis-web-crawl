---
title: "Changelog: [0.12.0] - 2026-04-19"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: [0.12.0] - 2026-04-19."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-9.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-11.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: [0.12.0] - 2026-04-19.

## [0.12.0] - 2026-04-19

### Added

- gnosis-mcp savings CLI and savings_report() backend method. Aggregates the new tokens_returned + tokens_baseline columns on search_access_log into a per-tool breakdown of estimated tokens saved. Token count uses a 4-chars-per-token heuristic — close enough to GPT/Claude tokenisers for relative trend tracking without needing a tiktoken dependency. Per-call savings accumulate over time; --days N windows the aggregation, --json emits the raw shape for piping into observability dashboards. When access_log is disabled (GNOSIS_MCP_ACCESS_LOG=false) the CLI reports zero with a hint explaining why.
- search_access_log.tokens_returned + tokens_baseline columns (sqlite_schema.py). Populated by search_docs and get_doc on every call. tokens_returned is what the caller received; tokens_baseline is what the caller would have spent reading the full document naively. ALTER TABLE ADD COLUMN migration in SqliteBackend.init_schema() retrofits existing databases idempotently; PostgresBackend.log_access() feature-detects the columns via information_schema and falls back to the old three-column INSERT so pre-0.12 PG schemas keep writing access rows while the user rolls out the new DDL.
- README tagline + before/after contrast updated to surface the concrete numbers (5–10× token savings, 92 % Hit@5) up top. Quick Start section now shows both pip install and uv tool install — the two install paths most users actually take in 2026.
- Landing-page (gnosismcp.com) metrics paragraph gained one sentence quantifying the token-cost delta (~300–800 returned vs 3,000–15,000 for a full Read, ~5–10× savings). Structural layout untouched.

### Security

## [0.11.7] - 2026-04-19

### Added

- GNOSIS_MCP_COLLAPSE_BY_DOC (server.py). Opt-in top-K deduplication — keeps at most one chunk per distinct file_path, preserving incoming rank order (so the highest-scoring chunk per doc wins). Rescues the failure mode where a long document with many similar chunks (e.g. a single llms-full.txt that chunks into 1000+ fragments) drowns out the rest of the results. Fetch limit scales to limit × 5 when enabled so there's enough headroom after collapse to still return limit distinct docs. Default off to preserve existing result shapes; GNOSIS_MCP_COLLAPSE_BY_DOC=true turns it on.
- GNOSIS_MCP_FTS5_TITLE_WEIGHT + GNOSIS_MCP_FTS5_CONTENT_WEIGHT (sqlite_backend.py). SQLite FTS5 column weights previously hardcoded as bm25(..., 10.0, 1.0) are now configurable via env vars. Defaults preserve the 10:1 title-vs-content ratio so existing rankings don't shift; downstream users with unusual docs (massive titles, wiki-style cross-references, etc.) can rebalance without forking.

### Changed

- Dead __all__ entries dropped (schema.py, parsers/git_history.py). SCHEMA_SQL, FileHistory, and GitIngestResult were re-exported via __all__ but never imported by any caller in the repo. SCHEMA_SQL is an implementation detail of get_init_sql(); the two dataclasses are internal data carriers. Public-API surface stays intact (GitCommit and GitIngestConfig remain exported).

### Fixed

- BFS crawl discovery silently swallowed fetch errors (crawl.py:477). The except Exception: continue block ate transient HTTP errors during link discovery, leaving users to wonder why their --max-urls 200 crawl only pulled 30 pages. Now logs at debug level so LOG_LEVEL=DEBUG reveals the dropped URLs without adding noise at the default level.

### Security
