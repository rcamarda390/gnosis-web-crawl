---
title: "Connecting to MCP Servers"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-2.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers.

> Connect Bifrost to external MCP servers via STDIO, HTTP, or SSE, or synthesize one from an OpenAPI document.

## Overview

Bifrost can connect to any MCP-compatible server to discover and execute tools. Each connection is called an MCP Client in Bifrost terminology.

## Connection Types

Bifrost supports four connection types:

| Type | Description | Best For |
| - | - | - |
| STDIO | Spawns a subprocess and communicates via stdin/stdout | Local tools, CLI utilities, scripts |
| HTTP | Sends requests to an HTTP endpoint | Remote APIs, microservices, cloud functions |
| SSE | Server-Sent Events for persistent connections | Real-time data, streaming tools |
| OpenAPI (beta) | Synthesizes an MCP server from an OpenAPI/Swagger document; each supported operation becomes a tool. In the UI this is the Generate from an OpenAPI spec server source | REST APIs that have no MCP server |

> [!NOTE]
>
> Authentication is configured separately from the connection protocol. STDIO inherits its environment from the spawned subprocess and has no per-call auth. HTTP supports five auth modes: none, headers, oauth, per_user_oauth, per_user_headers. SSE supports none, headers and oauth: the per-user modes open a new connection for each call, which an SSE stream does not allow. See [Authentication →](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md).

## STDIO Connections

STDIO connections launch external processes and communicate via standard input/output. Best for local tools and scripts.

```json theme={null}
{
  "name": "filesystem",
  "connection_type": "stdio",
  "stdio_config": {
    "command": "npx",
    "args": ["-y", "@anthropic/mcp-filesystem"],
    "envs": ["HOME", "PATH"]
  },
  "auth_type": "none",
  "tools_to_execute": ["*"]
}
```

Use Cases:

* Local filesystem operations
* Python/Node.js MCP servers
* CLI utilities and scripts
* Database tools with local credentials

> [!WARNING]
>
> Docker Users: When running Bifrost in Docker, STDIO connections may not work if the required commands (e.g., npx, python) are not installed in the container. For STDIO-based MCP servers, build a custom Docker image that includes the necessary dependencies, or use HTTP/SSE connections to externally hosted MCP servers.
