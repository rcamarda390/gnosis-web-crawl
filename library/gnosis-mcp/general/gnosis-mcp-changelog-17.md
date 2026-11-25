---
title: "Changelog: Added (cont. 1)"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Changelog: Added (cont. 1)."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-16.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-changelog-18.md
---

# Changelog

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CHANGELOG.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (cont. 1).

## Added (cont. 1)

- gnosis-mcp ingest --wipe — nuke every document before re-ingesting (nuclear reset for re-organized knowledge folders).
- [reranking] optional extra with ONNX cross-encoder reranker (onnx-community/ms-marco-MiniLM-L6-v2-ONNX, 22 M params, Apache 2.0). Off by default; enable via GNOSIS_MCP_RERANK_ENABLED=true or the rerank=true tool parameter.
- GNOSIS_MCP_RRF_K env var to tune hybrid-search Reciprocal Rank Fusion (default 60, the canonical value).
- /health REST endpoint now exposes search_stats (total / misses / hybrid / keyword counters).
- Benchmarks doc (docs/benchmarks.md) with methodology, scale curve to 10 000 docs, RAG-native metrics, PostgreSQL reproduction steps, and regression gates.
- Dependency floors bumped: mcp>=1.27, aiosqlite>=0.22, asyncpg>=0.30, onnxruntime>=1.22, tokenizers>=0.22, numpy>=2.0, sqlite-vec>=0.1.6, httpx>=0.28, trafilatura>=2.0, docutils>=0.22, pypdf>=5.0. Upper bounds retained.
- Pytest markers (sqlite_only, postgres_only, eval, bench, e2e) registered in pyproject.toml.
- GNOSIS_MCP_CRAWL_EXTRACT_TIMEOUT_S (default 30 s) caps per-page trafilatura extraction.
- First-run guidance: gnosis-mcp search against an empty database now hints to run gnosis-mcp ingest <path> first.
- REST request logging middleware: method, path, status, duration_ms at INFO (skips /health).
- Windows install paths documented in llms-install.md.

## Changed

- MCP protocol round-trip latency improved ~35 % (13.3 ms → 8.7 ms mean, 24.4 ms → 13.0 ms p95) via mcp SDK upgrade to 1.27.
- Ingest format dispatch refactored to a registry (_CONVERTERS in ingest.py) — adding a new format is now a single map entry.
- Duplicate search-result dict construction in server.py extracted to _format_search_result() helper.
- Tests gate the publish workflow (publish.yml): ruff check + pytest must pass before PyPI upload.
- MCP Registry publish step now has explicit error handling, timeout, and binary integrity check.
- vec0 initialization failure is now fail-fast when GNOSIS_MCP_EMBED_PROVIDER is configured (silent degradation hid hybrid-search breakage).
- Resource error responses include exception type and a hint to run gnosis-mcp check.
- _search_custom PostgreSQL fallback narrowed to asyncpg.UndefinedFunctionError, AmbiguousFunctionError, InvalidParameterValueError (was catching every exception).

## Fixed

- /health now bypasses Bearer auth even when GNOSIS_MCP_API_KEY is set — monitoring probes and load balancers were previously broken by returning 401. Regression test added in tests/test_rest_auth.py.
- Documentation claim alignment: corrected test count, format count, and tool count across README, llms.txt, llms-full.txt, and docs/show-hn.md.
- README links to llms-install.md from the Quick Start section.
- .coverage, htmlcov/, coverage.xml added to .gitignore.
- Removed orphaned demo.gif (not referenced) and stray sqlite:/ directory (CLI-misparse artefact).

## [0.10.12] - 2026-04-07

### Added

- Enriched get_related tool: Multi-hop traversal (depth=1-3), relation type filtering, and optional title/category enrichment via include_titles.
- get_graph_stats tool: Knowledge graph topology — orphans (disconnected docs), hubs (most connected), relation type distribution, edge/node counts.
- Content link extraction: ingest now parses [text](https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/path.md) markdown links and `[[wikilinks]]` from body content, stored as content_link relation type.
- GET /api/graph/stats REST endpoint: Same functionality as the MCP tool.
- gnosis-mcp fix-link-types CLI command: Migrate existing git-history links from generic relates_to to proper git_co_change and git_ref types.

### Changed

- Git history ingest now uses git_co_change (cross-file) and git_ref (source file) relation types instead of generic relates_to.
