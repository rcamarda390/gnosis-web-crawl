---
title: "Configuration Reference: Postgres-specific"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/config.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Configuration Reference: Postgres-specific."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config-3.md
---

# Configuration Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/config.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Configuration Reference: Postgres-specific.

## Postgres-specific

### GNOSIS_MCP_SCHEMA

Default public. Alternate schema for all gnosis-mcp tables.

### GNOSIS_MCP_CHUNKS_TABLE

Default documentation_chunks. Single name or comma-separated list —
with multiple tables, search queries use UNION ALL. All tables must share the
same schema (identical column names and types), and writes (ingest,
upsert_doc, delete_doc, update_metadata) target the first table in the
list.

### GNOSIS_MCP_LINKS_TABLE

Default documentation_links.

### GNOSIS_MCP_POOL_MIN / GNOSIS_MCP_POOL_MAX

asyncpg connection-pool bounds. Defaults 1 / 3.

### Column overrides (GNOSIS_MCP_COL_*)

When connecting to an existing schema with non-standard column names, map
each field:

| Env var                        | Logical column          |
| ------------------------------ | ----------------------- |
| GNOSIS_MCP_COL_FILE_PATH     | file_path             |
| GNOSIS_MCP_COL_CHUNK_INDEX   | chunk_index           |
| GNOSIS_MCP_COL_TITLE         | title                 |
| GNOSIS_MCP_COL_CATEGORY      | category              |
| GNOSIS_MCP_COL_CONTENT       | content               |
| GNOSIS_MCP_COL_AUDIENCE      | audience              |
| GNOSIS_MCP_COL_TAGS          | tags                  |
| GNOSIS_MCP_COL_EMBEDDING     | embedding             |
| GNOSIS_MCP_COL_TSV           | search_vector         |
| GNOSIS_MCP_COL_SOURCE_PATH   | source_path (links)   |
| GNOSIS_MCP_COL_TARGET_PATH   | target_path (links)   |
| GNOSIS_MCP_COL_RELATION_TYPE | relation_type (links) |

Every identifier is validated against ^[a-zA-Z_][a-zA-Z0-9_]*$ at startup
to prevent SQL injection via config.

## Precedence

1. Explicit env var.
2. Derived default (e.g. GNOSIS_MCP_BACKEND=auto inferring from URL).
3. Hard-coded default.

There is no file-based override layer. Restart the server to pick up env
changes.

## See also

- [CLI reference](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md)
- [MCP tools](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools.md)
- [REST API](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-rest-api.md)
