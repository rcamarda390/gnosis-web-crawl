---
title: "REST API Reference: Errors"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/rest-api.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use REST API Reference: Errors."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-rest-api.md
---

# REST API Reference

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/rest-api.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use REST API Reference: Errors.

## Errors

All errors return a JSON body with a single error key. The string is
human-readable, not a stable machine code — 401 is exactly Unauthorized,
while validation and lookup failures carry a descriptive message such as
Query parameter 'q' is required or Not found: docs/tools.md.

```json
{"error": "Not found: docs/tools.md"}
```

| Status | Meaning |
| ------ | ------- |
| 400 | Missing/invalid parameter. |
| 401 | Auth required or token invalid. |
| 404 | Document not found. |
| 413 | Payload too large (future — size cap on write endpoints). |
| 500 | Internal — check server logs. |

## Example: private intranet read-only mirror

```bash
# .env
GNOSIS_MCP_DATABASE_URL=postgresql://gnosis:pw@db:5432/gnosis
GNOSIS_MCP_EMBED_PROVIDER=local
GNOSIS_MCP_REST=true
GNOSIS_MCP_API_KEY=sk_prod_xxxxxxxxxxxxxxxxxxxxxxxx
GNOSIS_MCP_HOST=0.0.0.0
GNOSIS_MCP_CORS_ORIGINS=https://intranet.example.com

# compose.yaml — alongside your own front-end:
services:
  gnosis:
    image: ghcr.io/nicholasglazer/gnosis-mcp:latest
    command: gnosis-mcp serve --transport streamable-http --rest
    env_file: .env
    ports: ["8000:8000"]
    healthcheck:
      test: ["CMD", "curl", "-fsS", "http://localhost:8000/health"]
      interval: 30s
```

## See also

- [Configuration](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-config.md) — env vars that shape these endpoints.
- [MCP tools](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-tools.md) — same surface, but over MCP stdio / streamable.
- [CLI](by-subject/gnosis-mcp/docs/gnosis-mcp-docs-cli.md) — populate the index that REST / MCP read from.
