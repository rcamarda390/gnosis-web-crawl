---
title: "OpenAPI Servers: Limitations"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/openapi-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAPI Servers: Limitations."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-openapi-servers-4.md
---

# OpenAPI Servers

> Source: https://docs.getbifrost.ai/mcp/openapi-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAPI Servers: Limitations.

## Limitations

* One tool per operation; very large documents produce many tools. Above 128 tools the preview warns: restrict tools_to_execute to limit what the model sees. Above 1000 tools the document is rejected before any allow-list applies; reduce the document to at most 1000 supported operations.
* File uploads, binary and streaming bodies, OAuth-only APIs and externally referenced schemas are not supported (see above).
* The gateway exposes tools as <server>-<tool> within 64 characters, so long operationIds are shortened. A server name that leaves fewer than 16 characters for the tool (longer than 47 characters) is rejected for OpenAPI servers.
* A redirect to another host, or from https to plain http, is not followed when the call carries credentials, custom headers or query parameters; the model receives the redirect response instead, so credentials never reach a host the document did not name or travel unencrypted.
* Tool names depend on the document's operationIds. With a partial selection, renamed and newly added tools stay unselected until you tick them. If all previous tools were selected, every supported tool in the replacement document is selected, renamed and newly added ones included.

## Next Steps

* [Filtering](by-subject/bifrost/mcp/bifrost-mcp-filtering.md) to scope which tools each caller sees.
* [Tool Execution](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md) for how calls are run and timed out.
* [Authentication](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) for static and per-user headers.
