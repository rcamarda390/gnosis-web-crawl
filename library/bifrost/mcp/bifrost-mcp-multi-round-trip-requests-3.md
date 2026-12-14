---
title: "Multi Round-Trip Requests: Troubleshooting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/multi-round-trip-requests.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multi Round-Trip Requests: Troubleshooting."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-multi-round-trip-requests.md
  - by-subject/bifrost/mcp/bifrost-mcp-multi-round-trip-requests-2.md
---

# Multi Round-Trip Requests

> Source: https://docs.getbifrost.ai/mcp/multi-round-trip-requests.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multi Round-Trip Requests: Troubleshooting.

## Troubleshooting

### The client gets an error instead of the question

* The client connects on an earlier MCP version. Check that it supports MCP 2026-07-28.
* The client doesn't support that kind of question. A client that declares only form questions can't answer a link question, and the other way around.
* The call didn't come through the MCP gateway. Chat completions, the Responses API, agent mode and code mode can't ask a user.

### The client supports questions, but the tool still fails

The server is connected on an earlier MCP version. Set its max protocol version to auto, and check that the server supports MCP 2026-07-28.

### The server keeps asking to retry

A client connected through the gateway on MCP 2026-07-28 retries as the server asks. On other paths, Bifrost retries the call itself and, after three attempts, returns an error saying the server kept asking to retry.

## Next Steps

> [card] [MCP Apps](by-subject/bifrost/mcp/bifrost-mcp-apps.md)
>
> Serve your servers' interactive interfaces

> [card] [Tool Execution](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md)
>
> Run MCP tools through Bifrost

> [card] [Connecting to Servers](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md)
>
> Add MCP servers and set their protocol version

> [card] [Gateway Authentication](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md)
>
> Connect MCP clients to Bifrost
