---
title: "Code Mode: Enabling Code Mode"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Code Mode: Enabling Code Mode."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-4.md
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Code Mode: Enabling Code Mode.

## Enabling Code Mode

Code Mode must be enabled per MCP client. Once enabled, that client's tools are accessed through the four meta-tools rather than exposed directly. Its [MCP Apps](by-subject/bifrost/mcp/bifrost-mcp-apps.md) tools are then not listed on the gateway.

Best practice: Enable Code Mode for 3+ servers or any "heavy" server (web search, documents, databases).

> [tab] Web UI
>
> ### Enable Code Mode for a Client
>
> 1. Navigate to MCP Gateway in the sidebar
> 2. Click on a client row to open the configuration sheet
>
> MCP Client Configuration
>
> 3. In the Server Behavior section, toggle Code Mode Server to enabled
> 4. Click Save Changes
>
> Once enabled:
>
> * This client's tools are no longer in the default tool list
> * They become accessible through listToolFiles() and readToolFile()
> * The AI can write code using executeToolCode() to call them

> [tab] API
>
> ```bash theme={null}
> # When adding a new client
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "youtube",
>     "connection_type": "http",
>     "connection_string": "http://localhost:3001/mcp",
>     "tools_to_execute": ["*"],
>     "is_code_mode_client": true
>   }'
>
> # Or update an existing client
> curl -X PUT http://localhost:8080/api/mcp/client/{id} \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "youtube",
>     "connection_type": "http",
>     "connection_string": "http://localhost:3001/mcp",
>     "tools_to_execute": ["*"],
>     "is_code_mode_client": true
>   }'
> ```

## Enabling Code Mode (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "client_configs": [
>       {
>         "name": "youtube",
>         "connection_type": "http",
>         "connection_string": "http://localhost:3001/mcp",
>         "tools_to_execute": ["*"],
>         "is_code_mode_client": true
>       },
>       {
>         "name": "filesystem",
>         "connection_type": "stdio",
>         "stdio_config": {
>           "command": "npx",
>           "args": ["-y", "@anthropic/mcp-filesystem"]
>         },
>         "tools_to_execute": ["*"],
>         "is_code_mode_client": true
>       }
>     ]
>   }
> }
> ```

## Go SDK Setup

```go theme={null}
mcpConfig := &schemas.MCPConfig{
    ClientConfigs: []schemas.MCPClientConfig{
        {
            Name:             "youtube",
            ConnectionType:   schemas.MCPConnectionTypeHTTP,
            ConnectionString: bifrost.Ptr("http://localhost:3001/mcp"),
            ToolsToExecute:   []string{"*"},
            IsCodeModeClient: true, // Enable code mode
        },
        {
            Name:           "filesystem",
            ConnectionType: schemas.MCPConnectionTypeSTDIO,
            StdioConfig: &schemas.MCPStdioConfig{
                Command: "npx",
                Args:    []string{"-y", "@anthropic/mcp-filesystem"},
            },
            ToolsToExecute:   []string{"*"},
            IsCodeModeClient: true, // Enable code mode
        },
    },
}
```
