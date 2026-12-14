---
title: "Tool Execution"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/tool-execution.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Tool Execution."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-tool-execution-2.md
---

# Tool Execution

> Source: https://docs.getbifrost.ai/mcp/tool-execution.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Tool Execution.

> Execute MCP tools with full control over approval and conversation flow.

## Overview

When an LLM returns tool calls in its response, Bifrost does not automatically execute them. Instead, your application explicitly calls the tool execution API, giving you full control over:

* Which tool calls to execute
* User approval workflows
* Security validation
* Audit logging

The basic flow is: Chat Request → Review Tool Calls → Execute Tools → Continue Conversation. For detailed architecture diagrams, see the [MCP Architecture](by-subject/bifrost/architecture/bifrost-architecture-core-mcp.md) documentation.

## Authentication

The /v1/mcp/tool/execute endpoint uses the same authentication as other inference endpoints like /v1/chat/completions:

| Auth Configuration | Behavior |
| - | - |
| disable_auth_on_inference: true | No auth required |
| disable_auth_on_inference: false | Auth required |

Virtual keys and authentication are independent layers that work together. For details on how to use virtual keys with authentication, see [Authentication and Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md).

## End-to-End Example

> [tab] Gateway
>
> ### Step 1: Send Chat Request
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "openai/gpt-4o",
>     "messages": [
>       {
>         "role": "user",
>         "content": "List files in the current directory"
>       }
>     ]
>   }'
> ```
>
> Response with tool calls:
>
> ```json theme={null}
> {
>   "id": "chatcmpl-abc123",
>   "choices": [{
>     "index": 0,
>     "message": {
>       "role": "assistant",
>       "content": null,
>       "tool_calls": [{
>         "id": "call_xyz789",
>         "type": "function",
>         "function": {
>           "name": "filesystem_list_directory",
>           "arguments": "{\"path\": \".\"}"
>         }
>       }]
>     },
>     "finish_reason": "tool_calls"
>   }]
> }
> ```
>
> > [!NOTE]
> >
> > Tool names are prefixed with the MCP client name (e.g., filesystem_list_directory). This ensures uniqueness across multiple MCP clients.
>
> ### Step 2: Execute the Tool
>
> The request body matches the tool call object from the response:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/mcp/tool/execute \
>   -H "Content-Type: application/json" \
>   -d '{
>     "id": "call_xyz789",
>     "type": "function",
>     "function": {
>       "name": "filesystem_list_directory",
>       "arguments": "{\"path\": \".\"}"
>     }
>   }'
> ```
>
> Tool result response:
>
> ```json theme={null}
> {
>   "role": "tool",
>   "content": "[\"config.json\", \"main.go\", \"README.md\"]",
>   "tool_call_id": "call_xyz789"
> }
> ```
>
> ### Step 3: Continue the Conversation
>
> Assemble the full conversation history and continue:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "openai/gpt-4o",
>     "messages": [
>       {
>         "role": "user",
>         "content": "List files in the current directory"

## End-to-End Example (cont. 1)

>       },
>       {
>         "role": "assistant",
>         "content": null,
>         "tool_calls": [{
>           "id": "call_xyz789",
>           "type": "function",
>           "function": {
>             "name": "filesystem_list_directory",
>             "arguments": "{\"path\": \".\"}"
>           }
>         }]
>       },
>       {
>         "role": "tool",
>         "content": "[\"config.json\", \"main.go\", \"README.md\"]",
>         "tool_call_id": "call_xyz789"
>       }
>     ]
>   }'
> ```
>
> Final response:
>
> ```json theme={null}
> {
>   "choices": [{
>     "message": {
>       "role": "assistant",
>       "content": "The current directory contains 3 files:\n\n1. config.json - Configuration file\n2. main.go - Go source file\n3. README.md - Documentation"
>     },
>     "finish_reason": "stop"
>   }]
> }
> ```
