---
title: "Connecting to MCP Servers: Global Tool Manager Settings"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connecting to MCP Servers: Global Tool Manager Settings."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-6.md
  - by-subject/bifrost/mcp/bifrost-mcp-connecting-to-servers-8.md
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connecting to MCP Servers: Global Tool Manager Settings.

## Global Tool Manager Settings

Tool-manager behaviour is configured once and applies to every MCP server. Three of these can be overridden per server on a client_configs[] entry — tool_sync_interval, tool_execution_timeout, and max_instructions_length (which overrides the global max_instructions_per_client). In each case 0 or omitted means "use the global".

| Field | Type | Default | Description |
| - | - | - | - |
| tool_execution_timeout | integer / string | 30 | Tool-call upstream timeout. Integer = seconds, string = Go duration (e.g. "2m"). |
| max_agent_depth | integer | 10 | Maximum recursion depth in [agent mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md). |
| code_mode_binding_level | string | — | "server" or "tool" — controls how tools are exposed in the [code-mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md) VFS. |
| disable_auto_tool_inject | boolean | false | When true, MCP tools are not auto-injected into requests; callers must opt in via x-bf-mcp-include-tools (for LLM calls) |

> [tab] Web UI
>
> The MCP configuration panel under Settings → MCP exposes these knobs; the per-server overrides are set on each server's edit sheet (Edit in its actions menu), under Sync & Timeouts:
>
> MCP Gateway configuration panel showing tool execution timeout, agent depth, code mode binding level, tool sync interval, and auto tool inject toggle
>
> Edits apply immediately and are persisted to the running config.

## Global Tool Manager Settings (cont. 1)

> [tab] API
>
> The /api/config endpoint accepts the runtime client-config aliases (mcp_tool_execution_timeout, mcp_agent_depth, mcp_code_mode_binding_level, mcp_disable_auto_tool_inject). These are deprecated names that mirror the canonical mcp.tool_manager_config.* fields below — the runtime accepts both forms.
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_config": {
>       "mcp_tool_execution_timeout": 120,
>       "mcp_agent_depth": 3,
>       "mcp_code_mode_binding_level": "server",
>       "mcp_disable_auto_tool_inject": true
>     }
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "tool_manager_config": {
>       "tool_execution_timeout": "2m",
>       "max_agent_depth": 3,
>       "code_mode_binding_level": "server",
>       "disable_auto_tool_inject": true
>     },
>     "client_configs": [
>       { "name": "filesystem", "connection_type": "stdio", ... }
>     ]
>   }
> }
> ```

> [tab] Go SDK
>
> Set MCPConfig.ToolManagerConfig before passing it to bifrost.Init:
>
> ```go theme={null}
> mcpConfig := &schemas.MCPConfig{
>     ToolManagerConfig: &schemas.MCPToolManagerConfig{
>         ToolExecutionTimeout:  schemas.Duration(2 * time.Minute),
>         MaxAgentDepth:         3,
>         CodeModeBindingLevel:  schemas.CodeModeBindingLevelServer,
>         DisableAutoToolInject: true,
>     },
>     ClientConfigs: []*schemas.MCPClientConfig{
>         { Name: "filesystem", ConnectionType: schemas.MCPConnectionTypeSTDIO, /* ... */ },
>     },
> }
> ```

## Global Tool Manager Settings (cont. 2)

The matching client.mcp_tool_execution_timeout, client.mcp_agent_depth, client.mcp_code_mode_binding_level, and client.mcp_disable_auto_tool_inject fields are deprecated aliases kept for backward compatibility — prefer mcp.tool_manager_config.* in new config.json and Go SDK setups. The Web UI panel and /api/config continue to use the aliases because they edit the live client_config row directly.
