---
title: "Connecting to MCP Servers: Gateway Setup (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Gateway Setup (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-5.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Gateway Setup (cont. 1).

## Gateway Setup (cont. 1)

> [tab] API
>
> ### Add STDIO Client
>
> > [!NOTE]
> >
> > Registering a stdio client makes Bifrost run the given command as a subprocess of the gateway. If [dashboard
> > authentication](https://docs.getbifrost.ai/quickstart/gateway/setting-up-auth.md) is disabled or not yet configured, this call is refused - you
> > must either enable dashboard auth and authenticate first, or define the client in config.json instead. This
> > restriction applies only to connection_type: "stdio"; HTTP and SSE clients are unaffected.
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
>     "tools_to_execute": ["*"]
>   }'
> ```
>
> ### Add HTTP Client
>
> > [!NOTE]
> >
> > If [dashboard authentication](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md) is disabled or not yet
> > configured, an HTTP or SSE client whose connection_string resolves to a loopback,
> > private-network, link-local, or carrier-grade-NAT address is refused - you must either enable
> > dashboard auth and authenticate first, or define the client in config.json instead. The
> > http://localhost:3001/mcp example below is one such target. Clients pointed at a public
> > address (like the SSE example that follows) are unaffected either way.
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "web_search",
>     "connection_type": "http",
>     "connection_string": "http://localhost:3001/mcp",
>     "tools_to_execute": ["*"]
>   }'
> ```
>
> ### Add SSE Client
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \

## Gateway Setup (cont. 2)

>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "realtime_data",
>     "connection_type": "sse",
>     "connection_string": "https://api.example.com/mcp/sse",
>     "tools_to_execute": ["*"]
>   }'
> ```
>
> ### List All Clients
>
> ```bash theme={null}
> curl http://localhost:8080/api/mcp/clients
> ```
>
> Response:
>
> ```json theme={null}
> [
>   {
>     "config": {
>       "id": "abc123",
>       "name": "filesystem",
>       "connection_type": "stdio",
>       "stdio_config": {
>         "command": "npx",
>         "args": ["-y", "@anthropic/mcp-filesystem"]
>       }
>     },
>     "tools": [
>       {"name": "read_file", "description": "Read contents of a file"},
>       {"name": "write_file", "description": "Write contents to a file"},
>       {"name": "list_directory", "description": "List directory contents"}
>     ],
>     "state": "healthy"
>   }
> ]
> ```
