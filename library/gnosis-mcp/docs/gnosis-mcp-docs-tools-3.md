---
title: "MCP Tools Reference: update_metadata"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/tools.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use MCP Tools Reference: update_metadata."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools.md
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools-2.md
---

# MCP Tools Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/tools.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use MCP Tools Reference: update_metadata.

## update_metadata

Change metadata fields on every chunk of a document. Omitted fields stay
unchanged.

Parameters

| Name       | Type              |
| ---------- | ----------------- |
| path     | string          |
| title    | string?         |
| category | string?         |
| audience | string?         |
| tags     | list[string]?   |

## Resources

Resources are a read-only discovery surface. Clients call them via MCP's
resources/list and resources/read.

| URI                         | Returns                                               |
| --------------------------- | ----------------------------------------------------- |
| gnosis://docs             | List of all documents (path, title, category, chunks). |
| gnosis://docs/{path}      | Full content of one document by path.                 |
| gnosis://categories       | Categories with doc counts.                           |

## See also

- [CLI reference](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md) — how to populate the index.
- [Config reference](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md) — environment variables that change tool
  behaviour (size caps, limits, backends, webhooks).
- [REST API](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-rest-api.md) — same surface over HTTP when --rest is on.
