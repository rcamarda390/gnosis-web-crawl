---
title: "Connecting to MCP Servers: How It Works (cont. 2)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Connecting to MCP Servers: How It Works (cont. 2)."
relates_to: ["bifrost-mcp-connecting-to-servers", "bifrost-mcp-connecting-to-servers-8", "bifrost-mcp-connecting-to-servers-10"]
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Connecting to MCP Servers: How It Works (cont. 2).

## How It Works (cont. 2)

  <Tab title="MCP Gateway (/mcp)">
    **Configure** the client as above (Web UI, Management API, or config.json).

    **Send headers:** When an external MCP client (e.g., Claude Desktop, Cursor) connects to Bifrost's `/mcp` endpoint, include the allowed headers in that HTTP request. Bifrost forwards them during any tool call made within that session:

    ```json theme={null}
    {
      "mcpServers": {
        "bifrost": {
          "url": "http://localhost:8080/mcp",
          "headers": {
            "x-user-token": "eyJhbGci...",
            "x-tenant-id": "acme-corp"
          }
        }
      }
    }
    ```

    <Note>
      Header support in MCP client config varies by client. The above JSON format applies to clients that support custom headers (e.g., Claude Desktop, Cursor). Check your MCP client's documentation for the exact configuration syntax.
    </Note>
  </Tab>

  <Tab title="Go SDK">
    **Configure:**

    ```go theme={null}
    schemas.MCPClientConfig{
        Name:             "my_api",
        ConnectionType:   schemas.MCPConnectionTypeHTTP,
        ConnectionString: bifrost.Ptr("https://mcp.example.com/mcp"),
        AuthType:         schemas.MCPAuthTypeHeaders,
        Headers: map[string]schemas.EnvVar{
            "Authorization": {Value: "Bearer service-token"},
        },
        AllowedExtraHeaders: schemas.WhiteList{"x-user-token", "x-tenant-id", "x-request-id"},
        ToolsToExecute: []string{"*"},
    }
    ```

    **Send headers:** Set `BifrostContextKeyMCPExtraHeaders` on the context before calling `ChatCompletionRequest` or `ExecuteChatMCPTool`:

    ```go theme={null}
    bifrostCtx := schemas.NewBifrostContext(context.Background(), schemas.NoDeadline)
    bifrostCtx.SetValue(schemas.BifrostContextKeyMCPExtraHeaders, map[string][]string{
        "x-user-token": {"eyJhbGci..."},
        "x-tenant-id":  {"acme-corp"},
    })

    response, err := client.ChatCompletionRequest(bifrostCtx, request)
    ```
  </Tab>
</Tabs>

***

## Connection States

| State | Description |
| - | - |
| `healthy` | Client is active and tools are available |
| `unstable` | The last periodic health check failed transiently — self-heals, tool calls still attempted normally |
| `needs_reauth` | The connection credential died and needs an admin to reauthorize (server-level), or the retained admin discovery credential needs repair (per-user) |
| `pending_verification` | Declared (typically via config.json) with an auth type that needs a one-time admin step — complete it via the UI's Authorize/Verify button, `POST /api/mcp/client/{id}/initiate-verification` (OAuth types), or `POST /api/mcp/client/{id}/verify-headers` (per-user headers) |
| `disabled` | An admin intentionally turned the client off |
| `error` | A data-consistency fallback — the client is registered but missing from the runtime manager |
| `degraded` | Cluster-only: instances currently disagree on this client's state |

See [Connections, States & Lifecycles](./connections) for the full picture — connection mode, self-healing behavior, and per-auth-type lifecycles.
