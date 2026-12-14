---
title: "No Authentication"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/none.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use No Authentication."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-none-2.md
---

# No Authentication

> Source: https://docs.getbifrost.ai/mcp/auth/none.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use No Authentication.

> Connect to MCP servers that don't require any upstream credential.

## Overview

auth_type: "none" is the default. Use it for MCP servers that don't require any upstream authentication — public MCP services, local STDIO tools, internal services already protected at the network layer, etc.

This is also the only valid auth_type for STDIO connections; STDIO subprocesses inherit their environment from the spawning process and there is no per-call header to attach.

## When to use

* Public MCP servers with no auth
* Local STDIO tools (@anthropic/mcp-filesystem, etc.)
* Internal services already gated at the network or VPN layer
* Anything you'd hit with curl and no extra headers

If the upstream eventually adds a key, switch to [Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-headers.md) and refill the headers map. Note: connection_type and auth_type are immutable after creation — to change either, delete the MCP client and re-create it.

## Configuration

> [tab] Web UI
>
> 1. Navigate to MCP Gateway in the sidebar
> 2. Click New MCP Server
> 3. Pick a Connection Type (STDIO, HTTP, or SSE) and fill in the connection target
> 4. Leave Auth Type on None (the default)
> 5. Optionally configure tools_to_execute / tools_to_auto_execute
> 6. Click Create
>
> MCP client form with Auth Type set to None

> [tab] API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "public-service",
>     "connection_type": "http",
>     "connection_string": "https://public-mcp.example.com/mcp",
>     "auth_type": "none",
>     "tools_to_execute": ["*"]
>   }'
> ```
>
> Response:
>
> ```json theme={null}
> {
>   "status": "success",
>   "message": "MCP client created"
> }
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "public-service",
>         "connection_type": "http",
>         "connection_string": "https://public-mcp.example.com/mcp",
>         "auth_type": "none",
>         "tools_to_execute": ["*"]
>       }
>     ]
>   }
> }
> ```

## STDIO example

STDIO connections must use auth_type: "none":

> [tab] Web UI
>
> 1. New MCP Server → Connection Type: STDIO
> 2. Fill in Command, Args (comma-separated), and Envs (env-var names to pass through)
> 3. Auth Type stays on None
> 4. Click Create

> [tab] API
>
> > [!NOTE]
> >
> > auth_type: "none" for a STDIO client is about the upstream connection, not Bifrost's own admin
> > API - creating one still requires an authenticated admin session; see the note in
> > [Connecting to Servers](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md).
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -H "Authorization: Bearer <admin-session-token>" \
>   -d '{
>     "name": "filesystem",
>     "connection_type": "stdio",
>     "stdio_config": {
>       "command": "npx",
>       "args": ["-y", "@anthropic/mcp-filesystem"],
>       "envs": ["HOME", "PATH"]
>     },
>     "auth_type": "none",
>     "tools_to_execute": ["*"]
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "filesystem",
>         "connection_type": "stdio",
>         "stdio_config": {
>           "command": "npx",
>           "args": ["-y", "@anthropic/mcp-filesystem"],
>           "envs": ["HOME", "PATH"]
>         },
>         "auth_type": "none",
>         "tools_to_execute": ["*"]
>       }
>     ]
>   }
> }
> ```

> [!WARNING]
>
> Docker users: STDIO connections won't work if the spawned command (e.g., npx, python) isn't installed in the container. For STDIO-based MCP servers, build a custom Docker image that includes the dependencies, or host the server separately and connect via HTTP/SSE.
