---
title: "Code Mode: 4. executeToolCode"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Code Mode: 4. executeToolCode."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-6.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-8.md
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Code Mode: 4. executeToolCode.

## 4. executeToolCode

Executes Python code in a sandboxed Starlark interpreter with access to all code mode server tools.

Parameters:

* code (required): Python code to execute

Execution Environment:

* Python code runs in a Starlark interpreter (Python subset)
* All code mode servers are exposed as global objects (e.g., youtube, filesystem)
* Tool calls are synchronous - no async/await needed
* Use print() for logging (output captured in logs)
* Assign to result variable to return a value
* The model receives only what the script prints and the result value, never the raw tool responses (a nested call that failed is noted in one line)
* Tool execution timeout applies (default 30s)

Syntax notes:

* Use keyword arguments: server.tool(param="value") NOT server.tool({"param": "value"})
* Access dict values with brackets: result["key"] NOT result.key
* List comprehensions work: [x for x in items if x["active"]]

Example code:

```python theme={null}
# Search YouTube and return formatted results
results = youtube.search(query="AI news", maxResults=5)
titles = [item["snippet"]["title"] for item in results["items"]]
print("Found", len(titles), "videos")
result = {"titles": titles, "count": len(titles)}
```

## Binding Levels

Code Mode supports two binding levels that control how tools are organized in the virtual file system:

## Server-Level Binding (Default)

All tools from a server are grouped into a single .pyi file.

```
servers/
  youtube.pyi        ← Contains all youtube tools
  filesystem.pyi     ← Contains all filesystem tools
```

Best for:

* Servers with few tools
* When you want to see all tools at once
* Simpler discovery workflow

## Tool-Level Binding

Each tool gets its own .pyi file.

```
servers/
  youtube/
    search.pyi
    get_video.pyi
    get_channel.pyi
  filesystem/
    read_file.pyi
    write_file.pyi
    list_directory.pyi
```

Best for:

* Servers with many tools
* When tools have large/complex schemas
* More focused documentation per tool

## Configuring Binding Level

Binding level is a global setting that controls how Code Mode's virtual file system is organized. It affects how the AI discovers and loads tool definitions.

> [tab] Web UI
>
> Binding level can be viewed in the MCP configuration overview:
>
> MCP Gateway Configuration
>
> * Server-level (default): One .pyi file per MCP server
>   * Use when: 5-20 tools per server, want simple discovery
>   * Example: servers/youtube.pyi contains all YouTube tools
> * Tool-level: One .pyi file per individual tool
>   * Use when: 30+ tools per server, want minimal context bloat
>   * Example: servers/youtube/search.pyi, servers/youtube/list_channels.pyi
>
> Both modes use the same four-tool interface (listToolFiles, readToolFile, getToolDocs, executeToolCode). The choice is purely about context efficiency per read operation.

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "tool_manager_config": {
>       "code_mode_binding_level": "server"
>     }
>   }
> }
> ```
>
> Options: "server" (default) or "tool"

> [tab] Go SDK
>
> ```go theme={null}
> mcpConfig := &schemas.MCPConfig{
>     ToolManagerConfig: &schemas.MCPToolManagerConfig{
>         CodeModeBindingLevel: schemas.CodeModeBindingLevelTool, // or CodeModeBindingLevelServer
>     },
>     ClientConfigs: []schemas.MCPClientConfig{
>         // ... clients
>     },
> }
> ```

## Auto-Execution with Code Mode

Code Mode tools can be auto-executed in [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md), but with additional validation:

1. The listToolFiles and readToolFile tools are always auto-executable (they're read-only)
2. The executeToolCode tool is auto-executable only if all tool calls within the code are allowed
