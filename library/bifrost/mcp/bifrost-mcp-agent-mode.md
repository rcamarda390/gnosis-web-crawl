---
title: "Agent Mode (Auto-Execution)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/agent-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Agent Mode (Auto-Execution)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-agent-mode-2.md
---

# Agent Mode (Auto-Execution)

> Source: https://docs.getbifrost.ai/mcp/agent-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Agent Mode (Auto-Execution).

> Enable autonomous tool execution with configurable auto-approval for building AI agents.

> [!NOTE]
>
> This feature is only available on v1.4.0-prerelease1 and above.

## Overview

Agent Mode enables Bifrost to automatically execute tool calls without requiring explicit execution API calls for each tool. This transforms Bifrost from a simple gateway into an autonomous agent runtime.

> [!WARNING]
>
> Streaming Not Supported: Agent Mode is not compatible with streaming operations (chat_stream and responses_stream). Due to architectural limitations, the autonomous tool execution loop requires complete responses before proceeding to the next iteration (we cannot store all streaming chunks in memory just "in case" we get any tool calls, this would be a big anti-pattern). Use non-streaming endpoints (chat and responses) when Agent Mode is enabled.

When Agent Mode is enabled:

1. LLM returns tool calls in its response
2. Bifrost automatically executes auto-executable tools
3. Results are fed back to the LLM
4. Loop continues until no more tool calls OR max depth reached
5. Non-auto-executable tools are returned to your application for approval

> [!WARNING]
>
> Agent Mode requires explicit configuration. Tools must be marked as auto-executable via tools_to_auto_execute. By default, no tools are auto-executed.

## Configuration

Agent Mode requires two configurations:

1. tools_to_execute: Which tools are available (whitelist)
2. tools_to_auto_execute: Which tools can run automatically (subset of above)

### Tools To Execute vs Tools To Auto Execute

| Field | Purpose | Semantics |
| - | - | - |
| tools_to_execute | Tools available to the LLM | ["*"] = all, [] = none, ["a", "b"] = specific |
| tools_to_auto_execute | Tools that run without approval | Same semantics, must be subset of tools_to_execute |

> [!NOTE]
>
> A tool in tools_to_auto_execute that is NOT in tools_to_execute will be ignored. The execute list takes precedence.

## Gateway Setup

> [tab] Web UI
>
> ### Configuring Auto-Execute Tools
>
> 1. Navigate to MCP Gateway in the left sidebar
> 2. Click on a client to open its configuration sheet
> 3. Scroll to the Available Tools section
> 4. For each tool, toggle the Automatically execute tool switch
> 5. Click Save Changes to apply
>
> The auto-execute configuration is managed per-client, allowing fine-grained control over which tools run automatically vs. requiring manual approval.
>
> ### Global Agent Settings
>
> Configure max depth and other agent settings via:
>
> Gateway API:
>
> ```bash theme={null}
> # Update tool manager config
> curl -X PUT http://localhost:8080/api/settings/mcp/tool-manager-config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "max_agent_depth": 15,
>     "tool_execution_timeout": "45s",
>     "code_mode_binding_level": "tool"
>   }'
> ```
>
> config.json:
>
> ```json theme={null}
> {
>   "mcp": {
>     "tool_manager_config": {
>       "max_agent_depth": 15,
>       "tool_execution_timeout": "45s",
>       "code_mode_binding_level": "tool"
>     }
>   }
> }
> ```

> [tab] API
>
> ### Add Client with Auto-Execute Tools
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/mcp/client \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "filesystem",
>     "connection_type": "stdio",
>     "stdio_config": {
>       "command": "npx",
>       "args": ["-y", "@anthropic/mcp-filesystem"]
>     },
>     "tools_to_execute": ["*"],
>     "tools_to_auto_execute": ["read_file", "list_directory"]
>   }'
> ```
>
> ### Update Existing Client
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/mcp/client/{id} \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "filesystem",
>     "connection_type": "stdio",
>     "stdio_config": {
>       "command": "npx",
>       "args": ["-y", "@anthropic/mcp-filesystem"]
>     },
>     "tools_to_execute": ["*"],
>     "tools_to_auto_execute": ["*"]
>   }'
> ```
