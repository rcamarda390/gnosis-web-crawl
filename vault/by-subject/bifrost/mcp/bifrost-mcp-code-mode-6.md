---
title: "Code Mode: Configuring Binding Level"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Code Mode: Configuring Binding Level."
relates_to: ["bifrost-mcp-code-mode", "bifrost-mcp-code-mode-5", "bifrost-mcp-code-mode-7"]
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Code Mode: Configuring Binding Level.

## Configuring Binding Level

Binding level is a **global setting** that controls how Code Mode's virtual file system is organized. It affects how the AI discovers and loads tool definitions.

<Tabs>
  <Tab title="Web UI">
    Binding level can be viewed in the MCP configuration overview:

    <Frame>
      <img src="https://mintcdn.com/bifrost/XlPVYgXkIjrC4Czp/media/ui-mcp-config.png?fit=max&auto=format&n=XlPVYgXkIjrC4Czp&q=85&s=f9c61cc1c9c219e915a96c30f9a324d6" alt="MCP Gateway Configuration" width="4308" height="2628" data-path="media/ui-mcp-config.png" />
    </Frame>

    * **Server-level (default)**: One `.pyi` file per MCP server
      * Use when: 5-20 tools per server, want simple discovery
      * Example: `servers/youtube.pyi` contains all YouTube tools

    * **Tool-level**: One `.pyi` file per individual tool
      * Use when: 30+ tools per server, want minimal context bloat
      * Example: `servers/youtube/search.pyi`, `servers/youtube/list_channels.pyi`

    Both modes use the same four-tool interface (`listToolFiles`, `readToolFile`, `getToolDocs`, `executeToolCode`). The choice is purely about **context efficiency per read operation**.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "mcp": {
        "tool_manager_config": {
          "code_mode_binding_level": "server"
        }
      }
    }
    ```

    Options: `"server"` (default) or `"tool"`
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    mcpConfig := &schemas.MCPConfig{
        ToolManagerConfig: &schemas.MCPToolManagerConfig{
            CodeModeBindingLevel: schemas.CodeModeBindingLevelTool, // or CodeModeBindingLevelServer
        },
        ClientConfigs: []schemas.MCPClientConfig{
            // ... clients
        },
    }
    ```
  </Tab>
</Tabs>

***

## Auto-Execution with Code Mode

Code Mode tools can be auto-executed in [Agent Mode](./agent-mode), but with **additional validation**:

1. The `listToolFiles` and `readToolFile` tools are always auto-executable (they're read-only)
2. The `executeToolCode` tool is auto-executable **only if** all tool calls within the code are allowed

## How Validation Works

Validation happens at two points, and only the second one is the actual security guarantee:

1. **Pre-flight (heuristic, decides whether to ask before running).** When `executeToolCode` is
   called in agent mode, Bifrost scans the generated code's source text for `serverName.toolName()`
   calls and checks each against `tools_to_auto_execute` for that server. If every call it can
   identify is allowed, the code runs immediately without prompting; otherwise it's returned to
   the user for approval first. This is a best-effort scan over source text, not a full parse - it
   can only recognize the literal `server.tool(...)` call shape.
2. **At each tool call, while the code is running (authoritative).** Every time the running code
   actually invokes a tool - however it was referenced, including indirection a text scan can't
   see, like `getattr(server, name)(...)` or a dispatch table - Bifrost checks that specific tool
   again before making the call. When the code is running unattended in the agent loop, a tool
   not in `tools_to_auto_execute` is refused at that moment, regardless of how it was called or
   whether the pre-flight scan let the code run without asking. This is what makes the guarantee
   below hold even for code the pre-flight step couldn't fully analyze. If a plugin pre-hook
   rewrites the tool name, the rewritten name is the one checked.

Code that was returned for approval and then executed by your application (for example through
`/v1/mcp/tool/execute`) is not held to `tools_to_auto_execute`: approving it is the human
decision that list asks for. Every nested call is still limited to `tools_to_execute`.

**Example:**

```json theme={null}
{
  "name": "youtube",
  "tools_to_execute": ["*"],
  "tools_to_auto_execute": ["search"],
  "is_code_mode_client": true
}
```
