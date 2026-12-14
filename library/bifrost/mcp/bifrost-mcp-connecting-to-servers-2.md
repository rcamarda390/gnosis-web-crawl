---
title: "Connecting to MCP Servers: HTTP Connections"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: HTTP Connections."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-3.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: HTTP Connections.

## HTTP Connections

HTTP connections communicate with MCP servers via HTTP requests. Ideal for remote APIs, microservices, and cloud-hosted MCP services.

```json theme={null}
{
  "name": "web-search",
  "connection_type": "http",
  "connection_string": "https://mcp-server.example.com/mcp",
  "auth_type": "none",
  "tools_to_execute": ["*"]
}
```

For authenticated upstream servers, see [Authentication →](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) and pick the auth type that matches: [Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-headers.md), [OAuth 2.0](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md), [Per-User OAuth](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-oauth.md), or [Per-User Headers](by-subject/bifrost/mcp/bifrost-mcp-auth-per-user-headers.md).

#### Session Stickiness (HTTP only)

For a server-level client (auth_type oauth, headers, or none — not the per-user auth types below, which are always per-call regardless of this setting), needs_session_stickiness controls whether Bifrost holds one persistent upstream connection or dials fresh for every tool call:

| Value | Behavior |
| - | - |
| true | Sticky. One shared connection is opened once and reused for every tool call, with an automatic health-checked reconnect on failure. Lower per-call latency; if the connection's credential dies, the client needs an admin reauthorize to recover. |
| false / omitted (default) | Per-call. A fresh connection (and, for oauth, a fresh credential resolution) is opened for every tool call and closed immediately after. Slightly higher per-call latency, but a dead upstream credential only affects the calls made while it's dead — nothing to manually reconnect once it's fixed. |

Only meaningful for connection_type: "http" — sse and stdio connections are always sticky (an SSE session is inherently bound to its open stream, and STDIO needs a persistent subprocess), and explicitly setting needs_session_stickiness: false on either is rejected at creation.

## HTTP Connections (cont. 1)

> [tab] Web UI
>
> Toggle Maintain Persistent Connection under Server Behavior in the client's create/edit sheet (HTTP connections only):
>
> MCP client edit sheet showing the Maintain Persistent Connection toggle

> [tab] API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "shared-api",
>     "connection_type": "http",
>     "connection_string": "https://mcp-server.example.com/mcp",
>     "auth_type": "oauth",
>     "needs_session_stickiness": false
>   }'
> ```
>
> Omit the field to get the default (per-call). Existing clients can flip it via PUT /api/mcp/client/{id}.

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "shared-api",
>         "connection_type": "http",
>         "connection_string": "https://mcp-server.example.com/mcp",
>         "auth_type": "oauth",
>         "needs_session_stickiness": false
>       }
>     ]
>   }
> }
> ```

## SSE Connections

Server-Sent Events (SSE) connections provide a persistent transport to MCP servers that stream events. Supports none, headers and oauth; the per-user modes are refused, because each of their calls opens its own connection.

```json theme={null}
{
  "name": "live-data",
  "connection_type": "sse",
  "connection_string": "https://stream.example.com/mcp/sse",
  "auth_type": "none",
  "tools_to_execute": ["*"]
}
```

Use Cases:

* Real-time market data
* Live system monitoring
* Event-driven workflows
* Anything where the MCP server pushes notifications
