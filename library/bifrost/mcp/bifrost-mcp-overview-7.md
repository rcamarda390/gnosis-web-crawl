---
title: "Overview: Reconnection behavior"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Reconnection behavior."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-overview.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-6.md
  - by-subject/bifrost/mcp/bifrost-mcp-overview-8.md
---

# Overview

> Source: https://docs.getbifrost.ai/mcp/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Reconnection behavior.

## Reconnection behavior

How a client reconnects, and whether tool calls are affected while it does, depends on its connection type:

* HTTP and SSE clients reconnect make-before-break. Bifrost dials the new connection first; the existing connection keeps serving tool calls for the whole dial. Once the new connection is ready, the swap is atomic, and only then is the old connection closed. In practice this means credential rotation, reauthorization, and the automatic-refresh recycle described in [Automatic refresh](by-subject/bifrost/mcp/bifrost-mcp-auth-oauth.md) don't cause downtime for these clients.
* STDIO and in-process clients reconnect close-first. The existing connection (and, for STDIO, its subprocess) is closed before the new one is dialed, so there's a brief window where the client has no connection. This is deliberate: a STDIO reconnect spawns a new subprocess, and many STDIO servers hold exclusive resources (lockfiles, bound ports, singleton sockets) that a second instance can't acquire while the first is still running. STDIO reconnects are also almost always crash recovery, where the existing connection is already dead and there's nothing to keep serving.

Either way, a tool call that lands during a reconnect window is covered by [Auth failure recovery](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md) when the failure is auth-shaped; other failures during a close-first window surface as a normal connection error and are retried by the caller.

## Supported Protocol Versions

Bifrost supports the MCP protocol versions 2025-06-18, 2025-11-25 and 2026-07-28, as a client of your MCP servers and as a server to MCP clients.

| Connection | Versions |
| - | - |
| MCP clients connecting to Bifrost's gateway | All three; the client's version is used |
| HTTP MCP servers | All three, up to the max protocol version |
| STDIO MCP servers | All three, up to the max protocol version |
| SSE MCP servers | 2025-06-18 and 2025-11-25; 2026-07-28 has no SSE transport |

Versions are agreed per connection, so MCP clients and servers on different versions can work together through Bifrost.

## Max Protocol Version

The max protocol version is the newest MCP protocol version Bifrost offers an upstream server when it connects. The server can still negotiate an older one; a server that answers with a newer one fails to connect. auto means the newest version Bifrost supports (currently 2026-07-28); the other values are 2026-07-28, 2025-11-25, and 2025-06-18.

Set it globally under MCP Servers → MCP Settings or under the mcp section of config.json. Override it per server with max_protocol_version on a client_configs[] entry, for example to keep a server that misbehaves on the latest revision on an older one:

```json theme={null}
{
  "mcp": {
    "max_protocol_version": "auto",
    "client_configs": [
      {
        "name": "legacy_tools",
        "connection_type": "http",
        "connection_string": "https://legacy-mcp.example.com/mcp",
        "tools_to_execute": ["*"],
        "max_protocol_version": "2025-06-18"
      }
    ]
  }
}
```

Fresh installs start on auto. Deployments upgraded with existing MCP servers start at 2025-06-18, the version earlier releases used, until you switch the global setting to auto. Changing either setting reconnects the affected servers without a restart. See [Max Protocol Version](by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md) for the defaults and every way to set it.

## Request ID Tracking

For Agent Mode operations, Bifrost can track intermediate tool executions:

```go theme={null}
mcpConfig := &schemas.MCPConfig{
    FetchNewRequestIDFunc: func(ctx context.Context) string {
        // Generate unique ID per agent iteration
        return fmt.Sprintf("agent-%s-%d", ctx.Value("original-id"), time.Now().UnixMilli())
    },
}
```

This enables detailed audit trails for autonomous tool execution.
