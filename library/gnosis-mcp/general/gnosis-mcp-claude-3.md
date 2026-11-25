---
title: "Gnosis MCP -- MCP Documentation Server: Key Design Decisions"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP -- MCP Documentation Server: Key Design Decisions."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude-2.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude-4.md
---

# Gnosis MCP -- MCP Documentation Server

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP -- MCP Documentation Server: Key Design Decisions.

## Key Design Decisions

- Backend Protocol pattern: High-level Protocol (not connection wrapper) — PG and SQLite SQL differ too much for a thin wrapper
- FastMCP lifespan pattern: Backend created once via app_lifespan(), shared across tool calls
- Streamable HTTP transport: gnosis-mcp serve --transport streamable-http exposes /mcp endpoint via uvicorn. Supports remote deployment. Configure with --host / --port or GNOSIS_MCP_HOST / GNOSIS_MCP_PORT
- SQL injection prevention: All identifiers validated via regex in GnosisMcpConfig.__post_init__()
- Multi-table support: PostgreSQL only — GNOSIS_MCP_CHUNKS_TABLE accepts comma-separated tables, queries use UNION ALL
- Write gating: Write tools are withdrawn from tools/list when cfg.writable is false, _and_ still check it on every call. A read-only client sees six tools, not nine that can only fail
- Webhook notifications: Fire-and-forget POST to GNOSIS_MCP_WEBHOOK_URL on write operations
- Custom search delegation: Set GNOSIS_MCP_SEARCH_FUNCTION to use your own hybrid search (PostgreSQL only)
- Column overrides: GNOSIS_MCP_COL_* are for connecting to existing tables with non-standard names
- Frontmatter link extraction: ingest parses relates_to from frontmatter (comma-separated or YAML list), inserts into links table for get_related queries. Glob patterns are skipped.
- Content link extraction: ingest parses [text](https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/path.md) markdown links and `[[wikilinks]]` from body content, stored as relation_type='content_link'. Separate from frontmatter relates_to links
- Multi-hop graph traversal: get_related(depth=2) uses recursive CTE (PostgreSQL) or Python BFS (SQLite), max depth 3, cycle-safe
- Git history link types: Cross-file commit links use git_co_change, source file references use git_ref — separates noisy git links from curated documentation links
- Smart recursive chunking: ingest splits by H2 (primary), H3/H4 (for oversized sections), then paragraphs. Never splits inside fenced code blocks or tables

## Key Design Decisions (cont. 1)

- Content hashing: ingest skips unchanged files using SHA-256 hash comparison
- 4-tier embedding support: (1) Local ONNX via [embeddings] extra, (2) pre-computed embeddings via tools, (3) backfill with gnosis-mcp embed, (4) built-in hybrid search when query_embedding is provided
- Local ONNX embedder: local_embed.py — HuggingFace model auto-download, ONNX Runtime CPU inference, mean pooling, L2 normalization, Matryoshka dimension truncation
- sqlite-vec hybrid search: Reciprocal Rank Fusion (RRF) merges FTS5 keyword + vec0 cosine results. Better than linear blending for incompatible score scales.
- Zero embedding deps for remote providers: Remote providers use stdlib urllib.request — no new runtime dependencies
- HNSW vector index: PostgreSQL init-db creates an HNSW index for fast cosine similarity search
- FTS5 with porter tokenizer: SQLite uses FTS5 with porter stemming, sync triggers for INSERT/UPDATE/DELETE
- XDG-compliant paths: SQLite default at ~/.local/share/gnosis-mcp/docs.db, no platformdirs dependency
- Web crawl: crawl.py discovers URLs (sitemap.xml or BFS), fetches with httpx, extracts content with trafilatura, reuses chunk_by_headings() and backend.ingest_file() from ingest pipeline
- URL as file_path: Crawled pages use the full URL as file_path — no schema changes, works with existing search/get_doc
- Crawl cache: JSON sidecar at ~/.local/share/gnosis-mcp/crawl-cache.json for ETag/Last-Modified conditional requests
- Deferred web deps: [web] extra (httpx + trafilatura) imported only when crawl_url() is called — same pattern as [rst]/[pdf]
- Access tracking: search_access_log table records which documents are accessed via search_docs (top 3) and get_doc. get_context uses access frequency to surface important docs. Fire-and-forget logging, opt-out via GNOSIS_MCP_ACCESS_LOG=false
