---
title: "Overview: Server Instructions"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Server Instructions."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-4.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Server Instructions.

## Server Instructions

Per the MCP spec, a server may return an instructions string from initialize describing how
its tools should be used. Servers like GitHub's, Grafana's and Outline's use it to carry workflow
rules and workspace policy.

Instructions follow tools. They are forwarded on the /mcp initialize response to whatever a
caller is entitled to see, and injected into chat and responses requests as a system message
whenever Bifrost injects MCP tools into that request.

That second half is governed by the same setting as tools: with
mcp.tool_manager_config.disable_auto_tool_inject set, a request that carries no MCP tools
carries no instructions either. A block describing tools the model was never given would cost
tokens and invite calls it cannot make.

For the same reason, servers in [code mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md) are left out of this aggregate. Their
tools are not sent to the caller — the code mode tools stand in for them — so their guidance
travels with the server instead, in the stub file the model reads just before calling it. Nothing
is lost, and it is charged once per server opened rather than on every request. Code mode servers
are only named, on one line after the blocks, so the model knows they exist (see
[What the model knows up front](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md)):

```
MCP servers available through code mode: grafana, zoom. Each one is a server: find its tools with listToolFiles and readToolFile, then call them from executeToolCode as <server>.<tool>(...).
```

Each upstream's text is wrapped in a tagged block naming the server it came from:

```
<mcp_server name="github">
Always call get_me first to understand current user permissions.
</mcp_server>

<mcp_server name="deepwiki">
DeepWiki MCP provides AI-powered documentation…
</mcp_server>
```

## Server Instructions (cont. 1)

Tagged rather than markdown-headed because upstream instructions are usually markdown and often
contain their own headings — a heading delimiter would be indistinguishable from the content it
wraps. Text containing the block tag is neutralized, so one server cannot forge a boundary and
attribute its guidance to another.

The aggregate is scoped to what the caller may see: a request narrowed by x-bf-mcp-include-clients,
or served from a /mcp/<slug> Virtual MCP endpoint, only receives the instructions of the servers it
can actually reach. Each server's contribution is capped at 4096 bytes and the whole aggregate at
16384 bytes, with an explicit marker when anything is trimmed. Both bounds are configurable via
mcp.tool_manager_config.max_instructions_per_client and max_instructions_total (or the
MCP settings page); 0 keeps the default. A per-server cap above the total is rejected.

> [!WARNING]
>
> Instructions add tokens to every MCP-bearing LLM request and change the prompt prefix, which can
> invalidate provider-side prompt caching. Bound them with the size caps above, or turn off
> disable_auto_tool_inject to stop tools and instructions alike from being injected.

Verify what a client receives:

```bash theme={null}
curl -s -X POST http://localhost:8080/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"probe","version":"0.0.1"}}}' \
  | jq -r '.result.instructions // "«none»"'
```

## Endpoints

| Endpoint | Method | Purpose |
| - | - | - |
| /mcp | POST | JSON-RPC 2.0 messages for tool discovery and execution |
| /mcp | GET | Server-Sent Events (SSE) for persistent connections |

These endpoints serve the tools of the MCP servers you connect to Bifrost. To manage Bifrost itself from an MCP client, with its own HTTP API as tools, use the [Bifrost MCP server](by-subject/bifrost/features/bifrost-features-bifrost-mcp-server.md) at /v1/mcp.
