---
title: "MCP Tools Reference: search_git_history"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/tools.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use MCP Tools Reference: search_git_history."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools-3.md
---

# MCP Tools Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/tools.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use MCP Tools Reference: search_git_history.

## search_git_history

Search indexed git commit-history documents. Requires a prior
gnosis-mcp ingest-git … run.

Parameters

| Name        | Type      | Description                                          |
| ----------- | --------- | ---------------------------------------------------- |
| query     | string  | Search text (commit messages, file names, authors).  |
| author    | string? | Substring match on author name or email.             |
| since     | string? | YYYY-MM-DD — commits after.                        |
| until     | string? | YYYY-MM-DD — commits before.                       |
| file_path | string? | Restrict to a single file's history.                 |
| limit     | int     | Max results (default 5).                           |

Useful for answering "why does this code exist?" — finds the commit that
introduced a line rather than the line itself.

## get_context

Usage-weighted context summary. Two modes:

- Topical — topic provided. Runs search, enriches with access counts,
  returns the most-visited docs that match.
- Global — no topic. Returns the overall most-accessed docs plus
  high-level stats.

Parameters

| Name       | Type      | Default | Description                                    |
| ---------- | --------- | ------- | ---------------------------------------------- |
| topic    | string? | null  | Optional focus.                                |
| limit    | int     | 10    | Max docs.                                      |
| category | string? | null  | Restrict to a category.                        |

Returns a compact orientation summary (doc paths, titles, access counts,
categories). Designed for LLMs at session-start to prime working context.

## get_graph_stats

Knowledge-graph topology: orphan docs, hub docs (high degree), edge type
distribution, totals.

Parameters

| Name       | Type      | Description                     |
| ---------- | --------- | ------------------------------- |
| category | string? | Filter orphan detection scope.  |

Returns

```json
{
  "nodes": 412,
  "edges": 1_247,
  "orphans": 18,
  "hubs": [
    {"path": "README.md", "degree": 37},
    {"path": "docs/tools.md", "degree": 24}
  ],
  "by_relation_type": {
    "related": 612, "content_link": 410, "git_co_change": 225
  }
}
```

## Write tools

All write tools refuse when GNOSIS_MCP_WRITABLE is unset or false.
They also fire a fire-and-forget POST to GNOSIS_MCP_WEBHOOK_URL (if set)
so downstream systems can invalidate caches. See [config.md](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md)
for the SSRF-guard details.

## upsert_doc

Insert or replace a document. Splits content into chunks at paragraph
boundaries if it exceeds GNOSIS_MCP_CHUNK_SIZE.

Parameters

| Name         | Type              | Description                                                             |
| ------------ | ----------------- | ----------------------------------------------------------------------- |
| path       | string          | file_path (required). Used as primary key.                            |
| content    | string          | Full body. Rejected if longer than GNOSIS_MCP_MAX_DOC_BYTES (50 MB).   |
| title      | string?         | Falls back to first H1 of content.                                    |
| category   | string?         | Default "all".                                                        |
| audience   | string?         | Default "all".                                                        |
| tags       | list[string]?   | Stored per-chunk.                                                       |
| embeddings | list[list[f32]]?| Pre-computed vectors, one per chunk. Length must match split count.      |

Existing chunks for this path are deleted and replaced atomically. Use
update_metadata if you only want to change headers.

## delete_doc

Remove a document and all its chunks/links.

Parameters

| Name   | Type     | Description             |
| ------ | -------- | ----------------------- |
| path | string | File path to delete.    |
