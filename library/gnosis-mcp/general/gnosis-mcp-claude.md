---
title: "Gnosis MCP -- MCP Documentation Server"
category: general
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Gnosis MCP -- MCP Documentation Server."
relates_to:
  - by-subject/gnosis-mcp/general/gnosis-mcp-claude-2.md
---

# Gnosis MCP -- MCP Documentation Server

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/CLAUDE.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Gnosis MCP -- MCP Documentation Server.

Open-source Python MCP server for searchable documentation. Zero-config SQLite default, PostgreSQL optional.

> Dual-mode service (v0.14.0+): In addition to the Claude Code MCP (stdio) mode, gnosis-mcp runs as a production embeddings service — Dockerised, exposing POST /v1/embed (OpenAI-compatible) backed by local ONNX inference. External services use it as a self-hosted embeddings backend without calling any cloud API.

## Architecture

```
src/gnosis_mcp/
├── backend.py         # DocBackend Protocol + create_backend() factory
├── pg_backend.py      # PostgreSQL backend — asyncpg pool, $N params, tsvector, pgvector, UNION ALL
├── sqlite_backend.py  # SQLite backend — aiosqlite, FTS5 + sqlite-vec hybrid (RRF), ? params
├── sqlite_schema.py   # SQLite DDL — tables, FTS5 virtual table, vec0 virtual table, sync triggers
├── config.py          # GnosisMcpConfig frozen dataclass, backend auto-detection, GNOSIS_MCP_* env vars
├── db.py              # Backend lifecycle + FastMCP lifespan context manager
├── server.py          # FastMCP server: 9 tools + 3 resources + auto-embed queries
├── ingest.py          # File ingestion + converters: multi-format (.md/.txt/.ipynb/.toml/.csv/.json + optional .rst/.pdf), smart chunking, hashing
├── crawl.py           # Web crawler: sitemap/BFS URL discovery, robots.txt, ETag caching, trafilatura HTML→markdown, rate-limited async fetching
├── parsers/           # Non-file ingest sources
│   ├── __init__.py    # Package init
│   └── git_history.py # Git log → searchable markdown: parse commits, group by file, render, ingest via existing pipeline
├── watch.py           # File watcher: mtime polling, debounce, auto-re-ingest + auto-embed on changes
├── schema.py          # PostgreSQL DDL — tables, indexes, HNSW, hybrid search functions
├── embed.py           # Embedding providers: openai/ollama/custom/local, batch backfill
├── local_embed.py     # Local ONNX embedding engine — stdlib urllib model download, CPU inference
├── clients.py         # MCP client registry: per-client config render, managed-block writes, `setup`/`doctor` wiring
├── blocking.py        # Offloads CPU-bound local ONNX inference (embed + rerank) off the event loop: bounded semaphore, optional timeout
└── cli.py             # argparse CLI: serve, init-db, ingest, prune, ingest-git, crawl, search, embed, stats, export, diff, check, setup, doctor, cleanup, fix-link-types, eval, savings, usage
```

## Backend Protocol

All database operations go through DocBackend (a typing.Protocol in backend.py). Two implementations:

- PostgresBackend (pg_backend.py): asyncpg, $N params, ::vector casts, ts_rank, websearch_to_tsquery, <=>, information_schema queries, UNION ALL for multi-table
- SqliteBackend (sqlite_backend.py): aiosqlite, ? params, FTS5 MATCH + bm25(), sqlite-vec for hybrid search (RRF), sqlite_master for existence, PRAGMA table_info for column checks

Auto-detection: DATABASE_URL set to postgresql://... → PostgreSQL. Not set → SQLite at ~/.local/share/gnosis-mcp/docs.db. Override with GNOSIS_MCP_BACKEND=sqlite|postgres.

## Dependencies

Default install: mcp>=1.20 + aiosqlite>=0.20. Optional extras: [postgres] (asyncpg), [embeddings] (onnxruntime, tokenizers, numpy, sqlite-vec), [web] (httpx, trafilatura), [rst] (docutils), [pdf] (pypdf), [formats] (docutils + pypdf). Model download uses stdlib urllib (no huggingface-hub dependency).
