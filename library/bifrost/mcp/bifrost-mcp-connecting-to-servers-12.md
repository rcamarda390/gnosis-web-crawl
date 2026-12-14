---
title: "Connecting to MCP Servers: Connection States"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Connection States."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-11.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-13.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Connection States.

## Connection States

| State | Description |
| - | - |
| healthy | Client is active and tools are available |
| unstable | The last periodic health check failed transiently — self-heals, tool calls still attempted normally |
| needs_reauth | The connection credential died and needs an admin to reauthorize (server-level), or the retained admin discovery credential needs repair (per-user) |
| pending_verification | Declared (typically via config.json) with an auth type that needs a one-time admin step — complete it via the UI's Authorize/Verify button, POST /api/mcp/client/{id}/initiate-verification (OAuth types), or POST /api/mcp/client/{id}/verify-headers (per-user headers) |
| disabled | An admin intentionally turned the client off |
| error | A data-consistency fallback — the client is registered but missing from the runtime manager |
| degraded | Cluster-only: instances currently disagree on this client's state |

See [Connections, States & Lifecycles](by-subject/bifrost/mcp/bifrost-mcp-connections.md) for the full picture — connection mode, self-healing behavior, and per-auth-type lifecycles.

## Managing Clients at Runtime

> [tab] Gateway API
>
> Reconnect a client:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client/{id}/reconnect
> ```
>
> > [!NOTE]
> >
> > Reconnect returns 400 for any per-call client — a shared client running per-call ([needs_session_stickiness](by-subject/bifrost/mcp/bifrost-mcp-connections.md) false/omitted) as well as any per-user auth type — since none of them hold a shared upstream connection to re-establish. Also 400 for clients in pending_verification — complete the admin verification instead.
>
> Refresh a client's tools:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client/{id}/refresh-tools
> ```
>
> > [!NOTE]
> >
> > Different job from reconnect: this re-discovers the client's tool list from its upstream server instead of recycling the connection, so it applies to every client type — including the per-call ones reconnect returns 400 for. Use it when an upstream server's tools changed and you don't want to wait for the next periodic sync. See Manual Tool Refresh.
>
> Edit client configuration:
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/mcp/client/{id} \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "filesystem",
>     "connection_type": "stdio",
>     "stdio_config": {
>       "command": "npx",
>       "args": ["-y", "@anthropic/mcp-filesystem"]
>     },
>     "tools_to_execute": ["read_file", "list_directory"]
>   }'
> ```
>
> Remove a client:
>
> ```bash theme={null}
> curl -X DELETE http://localhost:8080/api/mcp/client/{id}
> ```

## Managing Clients at Runtime (cont. 1)

> [tab] Go SDK
>
> ```go theme={null}
> // Get all connected clients
> clients, err := client.GetMCPClients()
> for _, mcpClient := range clients {
>     fmt.Printf("Client: %s, State: %s, Tools: %d\n",
>         mcpClient.Config.Name,
>         mcpClient.State,
>         len(mcpClient.Tools))
> }
>
> // Reconnect a disconnected client
> err = client.ReconnectMCPClient("filesystem")
>
> // Add new client at runtime
> err = client.AddMCPClient(schemas.MCPClientConfig{
>     Name:           "new_client",
>     ConnectionType: schemas.MCPConnectionTypeHTTP,
>     ConnectionString: bifrost.Ptr("http://localhost:3002/mcp"),
>     ToolsToExecute: []string{"*"},
> })
>
> // Remove a client
> err = client.RemoveMCPClient("old_client")
>
> // Edit client tools
> err = client.EditMCPClientTools("filesystem", []string{"read_file", "list_directory"})
> ```

## Health Monitoring

Bifrost automatically monitors MCP client health with periodic checks every 10 seconds by default.

## Health Check Methods

By default, Bifrost uses the lightweight ping method for health checks. However, you can configure the health check method based on your MCP server's capabilities:

| Method | When to Use | Overhead | Fallback |
| - | - | - | - |
| Ping (default) | Server supports MCP ping protocol | Minimal | Best for most servers |
| ListTools | Server doesn't support ping, or you need heavier checks | Higher | More resource-intensive |
