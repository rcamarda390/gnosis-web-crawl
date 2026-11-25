---
title: "CLI Reference: serve"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use CLI Reference: serve."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli-3.md
---

# CLI Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/cli.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use CLI Reference: serve.

## serve

Start the MCP server.

```bash
gnosis-mcp serve [--transport {stdio,streamable-http,sse}]
                 [--host HOST] [--port PORT]
                 [--ingest PATH] [--watch PATH]
                 [--search-limit-max N] [--content-preview-chars N]
                 [--rest]
```

| Flag                      | Description                                                                                            |
| ------------------------- | ------------------------------------------------------------------------------------------------------ |
| --transport             | stdio (default, for editor clients) or streamable-http (serve over HTTP).                          |
| --host                  | HTTP bind (default 127.0.0.1; env GNOSIS_MCP_HOST).                                                |
| --port                  | HTTP port (default 8000; env GNOSIS_MCP_PORT).                                                     |
| --ingest                | Ingest this path before starting.                                                                      |
| --watch                 | Watch path for changes, auto-re-ingest (implies --ingest). Uses mtime polling with debounce.         |
| --search-limit-max      | Cap on the result limit an MCP client may request (default 20; env GNOSIS_MCP_SEARCH_LIMIT_MAX). |
| --content-preview-chars | Snippet length, in characters, in tool output (default 200; env GNOSIS_MCP_CONTENT_PREVIEW_CHARS). |
| --rest                  | Enable the REST API on the same HTTP port. See [rest-api.md](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-rest-api.md).                             |

Both tuning flags are applied to the server's environment before startup, so the
MCP tools, the REST routes, and the watcher all read the same values.

Started against an empty database, serve runs one idempotent DDL pass to
create the schema — wiring a client up before the first ingest works instead
of failing every call with no such table.

Examples

## serve (cont. 1)

```bash
# Default: stdio, SQLite at ~/.local/share/gnosis-mcp/docs.db
gnosis-mcp serve

# Network-accessible MCP + REST with local embeddings
GNOSIS_MCP_EMBED_PROVIDER=local \
gnosis-mcp serve --transport streamable-http --host 0.0.0.0 --rest

# Live-updating from a watched folder
gnosis-mcp serve --watch ./knowledge
```

## init-db

Create the tables, FTS5 / tsvector indexes, triggers, and (on Postgres) the
HNSW vector index. Idempotent.

```bash
gnosis-mcp init-db [--dry-run]
```

--dry-run prints the SQL without running it.

## ingest

Ingest local files. Walks directories, respects file type, chunks by
heading depth, skips unchanged files via content hash.

```bash
gnosis-mcp ingest PATH
    [--dry-run] [--force] [--embed]
    [--prune] [--wipe] [--include-crawled] [--include-generated]
```
