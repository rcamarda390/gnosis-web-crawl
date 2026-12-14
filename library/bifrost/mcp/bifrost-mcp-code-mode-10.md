---
title: "Code Mode: Configuring Execution Limits"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Code Mode: Configuring Execution Limits."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-9.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-11.md
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Code Mode: Configuring Execution Limits.

## Configuring Execution Limits

Limits are a global setting applied to every code mode execution, and they reload without a restart. Set only the fields you want to change: an omitted field, or 0, uses its default. Negative values are rejected, max_value_bytes must be 0 or at least 1024, and max_nesting_depth can be at most 1000, because value conversion recurses once per level.

> [!NOTE]
>
> Raising max_memory_bytes raises the budget of every concurrent execution. Size it against the gateway's memory and the number of code mode requests you expect to run at once.

> [tab] Web UI
>
> Open MCP Settings in the workspace configuration and edit the Code Mode Limits fields. Leave a field empty to use its default, then save.

> [tab] API
>
> PUT /api/config takes the whole client_config, so read the current one, set mcp_code_mode_limits, and send it back:
>
> ```bash theme={null}
> curl -s http://localhost:8080/api/config \
>   | jq '{client_config: (.client_config + {mcp_code_mode_limits: {max_steps: 5000000, max_memory_bytes: 268435456, max_tool_calls: 200}})}' \
>   | curl -X PUT http://localhost:8080/api/config -H "Content-Type: application/json" -d @-
> ```
>
> A client_config without mcp_code_mode_limits keeps the current limits; "mcp_code_mode_limits": {} resets every limit to its default.

> [tab] config.json
>
> ```json theme={null}
> {
>   "mcp": {
>     "tool_manager_config": {
>       "code_mode_limits": {
>         "max_steps": 5000000,
>         "max_memory_bytes": 268435456,
>         "max_tool_calls": 200
>       }
>     }
>   }
> }
> ```
>
> client_config.mcp_code_mode_limits is also accepted; mcp.tool_manager_config.code_mode_limits takes precedence when both are set.

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   mcp:
>     toolManagerConfig:
>       codeModeLimits:
>         maxSteps: 5000000
>         maxMemoryBytes: 268435456
>         maxToolCalls: 200
> ```

## Configuring Execution Limits (cont. 1)

> [tab] Go SDK
>
> ```go theme={null}
> mcpConfig := &schemas.MCPConfig{
>     ToolManagerConfig: &schemas.MCPToolManagerConfig{
>         CodeModeLimits: &schemas.MCPCodeModeLimits{
>             MaxSteps:       5_000_000,
>             MaxMemoryBytes: 256 << 20,
>             MaxToolCalls:   200,
>         },
>     },
> }
>
> // Change the limits at runtime; nil restores the defaults.
> err := client.UpdateCodeModeLimits(&schemas.MCPCodeModeLimits{MaxToolCalls: 500})
> ```

## Error Handling

Bifrost provides detailed error messages with hints:

```
Execution runtime error:

code.star:1:10: undefined: youtube

Hints:
Variable 'youtube' is not defined.
Note: Each executeToolCode call runs in a fresh scope — no variables persist between calls.
Available server keys: filesystem, youtubeAPI
Access tools using: server_name.tool_name(param="value")
```

A runtime error also names the script lines that led to it, in the Python traceback layout, one frame per line. Deep recursion keeps only the outermost frame and the innermost five frames, and a ... N more frames ... line stands in for the N frames left out between them:

```
Execution runtime error:

Traceback (most recent call last):
  code.star:4:14: in <toplevel>
  code.star:3:13: in main
Error: key "email" not in dict
```

## Timeouts

* Default: 30 seconds per tool call
* Configure via tool_execution_timeout in tool_manager_config
* A client's own tool_execution_timeout applies to that client's tools, as it does for a direct call, but it cannot outlast the script: the whole executeToolCode run ends at the global timeout, so a longer client timeout does not extend a nested call
* A call that runs out of time returns a timeout error. Bifrost stops waiting, but the server (or an in-process tool) may still finish the work, so the outcome of a timed-out call is unknown
