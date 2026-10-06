---
title: "Connecting to MCP Servers: Managing Clients at Runtime"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Connecting to MCP Servers: Managing Clients at Runtime."
relates_to: ["bifrost-mcp-connecting-to-servers", "bifrost-mcp-connecting-to-servers-9", "bifrost-mcp-connecting-to-servers-11"]
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Connecting to MCP Servers: Managing Clients at Runtime.

## Managing Clients at Runtime

<Tabs>
  <Tab title="Gateway API">
    **Reconnect a client:**

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/mcp/client/{id}/reconnect
    ```

    <Note>
      Reconnect returns `400` for any per-call client — a shared client running per-call ([`needs_session_stickiness`](./connections#two-independent-axes) false/omitted) as well as any per-user auth type — since none of them hold a shared upstream connection to re-establish. Also `400` for clients in `pending_verification` — complete the admin verification instead.
    </Note>

    **Edit client configuration:**

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/mcp/client/{id} \
      -H "Content-Type: application/json" \
      -d '{
        "name": "filesystem",
        "connection_type": "stdio",
        "stdio_config": {
          "command": "npx",
          "args": ["-y", "@anthropic/mcp-filesystem"]
        },
        "tools_to_execute": ["read_file", "list_directory"]
      }'
    ```

    **Remove a client:**

    ```bash theme={null}
    curl -X DELETE http://localhost:8080/api/mcp/client/{id}
    ```
  </Tab>

## Managing Clients at Runtime (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    // Get all connected clients
    clients, err := client.GetMCPClients()
    for _, mcpClient := range clients {
        fmt.Printf("Client: %s, State: %s, Tools: %d\n",
            mcpClient.Config.Name,
            mcpClient.State,
            len(mcpClient.Tools))
    }

    // Reconnect a disconnected client
    err = client.ReconnectMCPClient("filesystem")

    // Add new client at runtime
    err = client.AddMCPClient(schemas.MCPClientConfig{
        Name:           "new_client",
        ConnectionType: schemas.MCPConnectionTypeHTTP,
        ConnectionString: bifrost.Ptr("http://localhost:3002/mcp"),
        ToolsToExecute: []string{"*"},
    })

    // Remove a client
    err = client.RemoveMCPClient("old_client")

    // Edit client tools
    err = client.EditMCPClientTools("filesystem", []string{"read_file", "list_directory"})
    ```
  </Tab>
</Tabs>

***

## Health Monitoring

Bifrost automatically monitors MCP client health with periodic checks every 10 seconds by default.

## Health Check Methods

By default, Bifrost uses the lightweight **ping method** for health checks. However, you can configure the health check method based on your MCP server's capabilities:

| Method | When to Use | Overhead | Fallback |
| - | - | - | - |
| **Ping** (default) | Server supports MCP ping protocol | Minimal | Best for most servers |
| **ListTools** | Server doesn't support ping, or you need heavier checks | Higher | More resource-intensive |

## Configuring Health Check Method

You can toggle the `is_ping_available` setting for each client:

#### Via Web UI

1. Navigate to **MCP Gateway** and select a server
2. In the configuration panel, toggle **"Ping Available for Health Check"**
3. Enable: Uses lightweight ping for health checks
4. Disable: Uses listTools method for health checks instead

<Frame>
  <img src="https://mintcdn.com/bifrost/kkf6H5fD6hL884aA/media/ui-mcp-ping-available.png?fit=max&auto=format&n=kkf6H5fD6hL884aA&q=85&s=7b3fb8b5452cc505e6a1e70d313c637a" alt="Ping Available Toggle" width="3492" height="2368" data-path="media/ui-mcp-ping-available.png" />
</Frame>

#### Via API

```bash theme={null}
curl -X PUT http://localhost:8080/api/mcp/client/{id} \
  -H "Content-Type: application/json" \
  -d '{
    "name": "my_server",
    "is_ping_available": false
  }'
```

#### Via config.json

```json theme={null}
{
  "mcp": {
    "client_configs": [
      {
        "name": "filesystem",
        "connection_type": "stdio",
        "is_ping_available": true,
        "stdio_config": {
          "command": "npx",
          "args": ["-y", "@anthropic/mcp-filesystem"]
        }
      }
    ]
  }
}
```

#### Via Go SDK

```go theme={null}
err := client.EditMCPClient(context.Background(), schemas.MCPClientConfig{
    ID:               "filesystem",
    Name:             "filesystem",
    IsPingAvailable:  false,  // Use listTools instead of ping
    ToolsToExecute:   []string{"*"},
})
```
