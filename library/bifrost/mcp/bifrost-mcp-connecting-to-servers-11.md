---
title: "Connecting to MCP Servers: How It Works (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: How It Works (cont. 1)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-10.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-12.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: How It Works (cont. 1).

## How It Works (cont. 1)

> [tab] Management API
>
> Configure: Include allowed_extra_headers when creating or updating a client:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "my_api",
>     "connection_type": "http",
>     "connection_string": "https://mcp.example.com/mcp",
>     "auth_type": "headers",
>     "headers": {
>       "Authorization": "Bearer service-token"
>     },
>     "allowed_extra_headers": ["x-user-token", "x-tenant-id", "x-request-id"],
>     "tools_to_execute": ["*"]
>   }'
> ```
>
> Send headers: Include the allowed headers in any inference request:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -H "x-user-token: eyJhbGci..." \
>   -H "x-tenant-id: acme-corp" \
>   -d '{
>     "model": "openai/gpt-4o",
>     "messages": [{"role": "user", "content": "Look up my account details"}]
>   }'
> ```

> [tab] Config File
>
> Configure:
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "my_api",
>         "connection_type": "http",
>         "connection_string": "https://mcp.example.com/mcp",
>         "auth_type": "headers",
>         "headers": {
>           "Authorization": "Bearer service-token"
>         },
>         "allowed_extra_headers": ["x-user-token", "x-tenant-id", "x-request-id"],
>         "tools_to_execute": ["*"]
>       }
>     ]
>   }
> }
> ```
>
> Send headers: Include the allowed headers in any inference request:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -H "x-user-token: eyJhbGci..." \
>   -H "x-tenant-id: acme-corp" \
>   -d '{
>     "model": "openai/gpt-4o",
>     "messages": [{"role": "user", "content": "Look up my account details"}]
>   }'
> ```

## How It Works (cont. 2)

> [tab] MCP Gateway (/mcp)
>
> Configure the client as above (Web UI, Management API, or config.json).
>
> Send headers: When an external MCP client (e.g., Claude Desktop, Cursor) connects to Bifrost's /mcp endpoint, include the allowed headers in that HTTP request. Bifrost forwards them during any tool call made within that session:
>
> ```json theme={null}
> {
>   "mcpServers": {
>     "bifrost": {
>       "url": "http://localhost:8080/mcp",
>       "headers": {
>         "x-user-token": "eyJhbGci...",
>         "x-tenant-id": "acme-corp"
>       }
>     }
>   }
> }
> ```
>
> > [!NOTE]
> >
> > Header support in MCP client config varies by client. The above JSON format applies to clients that support custom headers (e.g., Claude Desktop, Cursor). Check your MCP client's documentation for the exact configuration syntax.

> [tab] Go SDK
>
> Configure:
>
> ```go theme={null}
> schemas.MCPClientConfig{
>     Name:             "my_api",
>     ConnectionType:   schemas.MCPConnectionTypeHTTP,
>     ConnectionString: bifrost.Ptr("https://mcp.example.com/mcp"),
>     AuthType:         schemas.MCPAuthTypeHeaders,
>     Headers: map[string]schemas.EnvVar{
>         "Authorization": {Value: "Bearer service-token"},
>     },
>     AllowedExtraHeaders: schemas.WhiteList{"x-user-token", "x-tenant-id", "x-request-id"},
>     ToolsToExecute: []string{"*"},
> }
> ```
>
> Send headers: Set BifrostContextKeyMCPExtraHeaders on the context before calling ChatCompletionRequest or ExecuteChatMCPTool:
>
> ```go theme={null}
> bifrostCtx := schemas.NewBifrostContext(context.Background(), schemas.NoDeadline)
> bifrostCtx.SetValue(schemas.BifrostContextKeyMCPExtraHeaders, map[string][]string{
>     "x-user-token": {"eyJhbGci..."},
>     "x-tenant-id":  {"acme-corp"},
> })
>
> response, err := client.ChatCompletionRequest(bifrostCtx, request)
> ```
