---
title: "Connecting to MCP Servers: Configuring Health Check Method"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Configuring Health Check Method."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-12.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-14.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Configuring Health Check Method.

## Configuring Health Check Method

You can toggle the is_ping_available setting for each client:

#### Via Web UI

1. Navigate to MCP Gateway and select a server
2. In the configuration panel, toggle "Ping Available for Health Check"
3. Enable: Uses lightweight ping for health checks
4. Disable: Uses listTools method for health checks instead

Ping Available Toggle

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

## Health Check Behavior

When a client's periodic health check fails:

1. State changes to unstable — purely informational, tool calls are still attempted normally against it
2. You can also reconnect manually via API or UI, though unstable self-heals on its own once the next check succeeds

Note: Changing is_ping_available takes effect immediately without requiring a client reconnection.

## Connection Resilience and Retry Logic

Bifrost automatically implements exponential backoff retry logic to handle transient network failures and temporary service unavailability. This ensures that brief connection issues don't immediately cause tool unavailability.

> [!WARNING]
>
> Important: Bifrost only retries on transient errors (network failures, timeouts, temporary service unavailability). Permanent errors like authentication failures, configuration errors, and missing commands fail immediately without retry.

Clients defined in config.json connect in the background at startup. Bifrost starts serving at once, each client's tools become available as soon as it connects, and a client that cannot be reached is marked unstable and retried every 10 seconds without delaying the others.

## Automatic Retry Strategy

Bifrost retries failed operations using the following strategy, as implemented by ExecuteWithRetry and DefaultRetryConfig in the MCP layer:

| Parameter | Value | Description |
| - | - | - |
| Max Retries (DefaultRetryConfig.MaxRetries) | 5 | Retries after the initial attempt (6 attempts total) |
| Initial Backoff (DefaultRetryConfig.InitialBackoff) | 1 second | Starting backoff duration before doubling |
| Max Backoff (DefaultRetryConfig.MaxBackoff) | 30 seconds | Maximum wait time between retries |
| Backoff Multiplier | 2x | Exponential growth between attempts |

Backoff Progression (matches ExecuteWithRetry with DefaultRetryConfig):

* Attempt 1: Initial attempt (no wait)
* Attempt 2: Wait 1s, then retry (and double backoff to 2s)
* Attempt 3: Wait 2s, then retry (and double backoff to 4s)
* Attempt 4: Wait 4s, then retry (and double backoff to 8s)
* Attempt 5: Wait 8s, then retry (and double backoff to 16s)
* Attempt 6: Wait 16s, then retry (backoff capped at 30s max)
