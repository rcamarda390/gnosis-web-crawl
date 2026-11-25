---
title: "Gnosis MCP -- MCP Documentation Server: Tools"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP -- MCP Documentation Server: Tools."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude.md
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude-3.md
---

# Gnosis MCP -- MCP Documentation Server

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP -- MCP Documentation Server: Tools.

## Tools

### Read (always available)

1. search_docs(query, category?, limit?, query_embedding?) -- keyword (FTS5/tsvector), hybrid (with embedding on SQLite via sqlite-vec or PG via pgvector), or custom function search. Auto-embeds query when local provider configured.
2. get_doc(path, max_length?) -- reassemble document chunks by file_path + chunk_index (optional truncation)
3. get_related(path, depth?, relation_type?, include_titles?) -- bidirectional link graph query with multi-hop traversal
4. search_git_history(query, author?, since?, until?, file_path?, limit?) -- search indexed git commit history by message, author, date range, or file
5. get_context(topic?, limit?, category?) -- usage-weighted context summary. With topic: search + access count enrichment. Without topic: most-accessed docs + stats.
6. get_graph_stats(category?) -- knowledge graph topology: orphans, hubs, relation distribution, edge/node counts

### Write (requires GNOSIS_MCP_WRITABLE=true)

7. upsert_doc(path, content, title?, category?, audience?, tags?, embeddings?) -- insert/replace document with auto-chunking (optional pre-computed embeddings)
8. delete_doc(path) -- delete document chunks + links
9. update_metadata(path, title?, category?, audience?, tags?) -- update metadata on all chunks

## Resources

- gnosis://docs -- list all documents (path, title, category, chunk count)
- gnosis://docs/{path} -- read document content by path
- gnosis://categories -- list categories with doc counts

## REST API (optional, v0.10.0+)

Enable with --rest flag or GNOSIS_MCP_REST=true. Runs alongside MCP on the same HTTP port.

- GET /health — server status, version, doc count
- GET /api/search?q=&limit=&category= — search docs (auto-embeds with local provider)
- GET /api/docs/{path} — get document by file path
- GET /api/docs/{path}/related — get related documents
- GET /api/categories — list categories with counts
- POST /v1/embed — OpenAI-compatible embeddings ({texts, model?} → {model, dim, vectors, usage}). v0.14.0+. Lets external services use gnosis-mcp as a self-hosted embeddings backend with their choice of ONNX model (mdbr-leaf-ir / multilingual-e5-large / BGE-M3 / etc.).
- GET /api/context?topic=&limit=&category= — usage-weighted context summary
- GET /api/graph/stats?category= — knowledge graph topology

Config: GNOSIS_MCP_CORS_ORIGINS (comma-separated or *), GNOSIS_MCP_API_KEY (Bearer auth).
New file: rest.py — Starlette routes, own backend lifespan, CORS + auth middleware.
