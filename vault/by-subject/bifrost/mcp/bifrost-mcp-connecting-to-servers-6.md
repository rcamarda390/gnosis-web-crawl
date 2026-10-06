---
title: "Connecting to MCP Servers: Global Tool Manager Settings"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/connecting-to-servers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Connecting to MCP Servers: Global Tool Manager Settings."
relates_to: ["bifrost-mcp-connecting-to-servers", "bifrost-mcp-connecting-to-servers-5", "bifrost-mcp-connecting-to-servers-7"]
---

# Connecting to MCP Servers

> Source: https://docs.getbifrost.ai/mcp/connecting-to-servers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Connecting to MCP Servers: Global Tool Manager Settings.

## Global Tool Manager Settings

Tool-manager behaviour is configured once and applies to every MCP server. There are no per-server overrides for these four knobs — the only per-server tool-manager-adjacent setting is `tool_sync_interval` on each `client_configs[]` entry.

| Field | Type | Default | Description |
| - | - | - | - |
| `tool_execution_timeout` | integer / string | `30` | Tool-call upstream timeout. Integer = seconds, string = Go duration (e.g. `"2m"`). |
| `max_agent_depth` | integer | `10` | Maximum recursion depth in [agent mode](./agent-mode). |
| `code_mode_binding_level` | string | — | `"server"` or `"tool"` — controls how tools are exposed in the [code-mode](./code-mode) VFS. |
| `disable_auto_tool_inject` | boolean | `false` | When `true`, MCP tools are not auto-injected into requests; callers must opt in via `x-bf-mcp-include-tools` (for LLM calls) |

<Tabs>
  <Tab title="Web UI">
    The MCP configuration panel under **Settings → MCP** exposes these four knobs plus `tool_sync_interval`:

    <Frame>
      <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-config.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=f9c61cc1c9c219e915a96c30f9a324d6" alt="MCP Gateway configuration panel showing tool execution timeout, agent depth, code mode binding level, tool sync interval, and auto tool inject toggle" width="4308" height="2628" data-path="media/ui-mcp-config.png" />
    </Frame>

    Edits apply immediately and are persisted to the running config.
  </Tab>

  <Tab title="API">
    The `/api/config` endpoint accepts the runtime client-config aliases (`mcp_tool_execution_timeout`, `mcp_agent_depth`, `mcp_code_mode_binding_level`, `mcp_disable_auto_tool_inject`). These are deprecated names that mirror the canonical `mcp.tool_manager_config.*` fields below — the runtime accepts both forms.

## Global Tool Manager Settings (cont. 1)

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/config \
      -H "Content-Type: application/json" \
      -d '{
        "client_config": {
          "mcp_tool_execution_timeout": 120,
          "mcp_agent_depth": 3,
          "mcp_code_mode_binding_level": "server",
          "mcp_disable_auto_tool_inject": true
        }
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "mcp": {
        "tool_manager_config": {
          "tool_execution_timeout": "2m",
          "max_agent_depth": 3,
          "code_mode_binding_level": "server",
          "disable_auto_tool_inject": true
        },
        "client_configs": [
          { "name": "filesystem", "connection_type": "stdio", ... }
        ]
      }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    Set `MCPConfig.ToolManagerConfig` before passing it to `bifrost.Init`:

    ```go theme={null}
    mcpConfig := &schemas.MCPConfig{
        ToolManagerConfig: &schemas.MCPToolManagerConfig{
            ToolExecutionTimeout:  schemas.Duration(2 * time.Minute),
            MaxAgentDepth:         3,
            CodeModeBindingLevel:  schemas.CodeModeBindingLevelServer,
            DisableAutoToolInject: true,
        },
        ClientConfigs: []*schemas.MCPClientConfig{
            { Name: "filesystem", ConnectionType: schemas.MCPConnectionTypeSTDIO, /* ... */ },
        },
    }
    ```
  </Tab>
</Tabs>

The matching `client.mcp_tool_execution_timeout`, `client.mcp_agent_depth`, `client.mcp_code_mode_binding_level`, and `client.mcp_disable_auto_tool_inject` fields are deprecated aliases kept for backward compatibility — prefer `mcp.tool_manager_config.*` in new `config.json` and Go SDK setups. The Web UI panel and `/api/config` continue to use the aliases because they edit the live `client_config` row directly.

***
