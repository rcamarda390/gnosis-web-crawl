---
title: "Connect model and tool calls"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/integrating-your-agent.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Connect model and tool calls."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent-2.md
---

# Connect model and tool calls

> Source: https://docs.getbifrost.ai/features/agent-gateway/integrating-your-agent.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Connect model and tool calls.

> Preserve caller attribution and connect A2A tasks to their LLM and MCP logs.

Agent Gateway sees the traffic between your client and agent. To see the model and tool calls inside that work, send those calls through Bifrost too.

Your agent must supply two pieces of information: who is making the call, and which conversation and task it belongs to.

## Reuse the caller's credential

Enable [Forward Bifrost authentication](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md) on the registration. In your agent server, read the accepted credential that Bifrost forwards and reuse it on requests to Bifrost's LLM and MCP endpoints.

For a client authenticated with x-bf-vk, this means forwarding that same header value. If you use a supported enterprise identity credential, preserve its accepted header and value. See [authentication](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md) for header collisions and server configuration.

The caller also needs permission to use the requested model and MCP tools. Permission to call the agent is a separate grant.

## Attach the correlation headers

> [!TIP]
>
> On every LLM and MCP request made for an A2A task, send x-bf-session-id with the A2A context ID and x-bf-agent-correlation-id with the A2A task ID. The agent correlation ID is the task ID itself.

| Header | Value from the A2A server's execution context | Used for |
| - | - | - |
| x-bf-session-id | Context ID | The whole conversation's LLM and MCP logs. |
| x-bf-agent-correlation-id | Task ID | The model and tool calls for this task. |
| x-bf-vk, or the accepted identity header | Forwarded caller credential | Access checks and caller attribution. |

```mermaid theme={null}
flowchart TD
    Context["A2A context ID"] --> Session["x-bf-session-id"]
    Task["A2A task ID"] --> Correlation["x-bf-agent-correlation-id"]
    Session --> Calls["Agent sends both headers on<br/>Bifrost LLM and MCP requests"]
    Correlation --> Calls
    Calls --> Logs["Agent Logs links the session and task<br/>to LLM Logs and MCP Logs"]
```

Use the task and context IDs assigned by your A2A server. For a new task, read them from the server's execution context before making its first model call. Do not substitute the JSON-RPC request ID, message ID, or an unrelated tracing UUID.

## LLM request

The following is the outgoing request your agent makes. The environment variables represent values read from the current task, not one global credential shared across callers.

```bash theme={null}
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-vk: $CALLER_BIFROST_VK" \
  -H "x-bf-session-id: $A2A_CONTEXT_ID" \
  -H "x-bf-agent-correlation-id: $A2A_TASK_ID" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [
      {"role": "user", "content": "Explain how to reuse one HTTP client across requests."}
    ]
  }'
```

## MCP request

First connect an MCP server in MCP Servers → Library or Catalog, and grant the caller access to its tools. Use the exact registered tool name from the catalog.

```bash theme={null}
curl 'http://localhost:8080/v1/mcp/tool/execute?format=chat' \
  -H "Content-Type: application/json" \
  -H "x-bf-vk: $CALLER_BIFROST_VK" \
  -H "x-bf-session-id: $A2A_CONTEXT_ID" \
  -H "x-bf-agent-correlation-id: $A2A_TASK_ID" \
  -d '{
    "id": "lookup-1",
    "type": "function",
    "function": {
      "name": "Context7-resolve-library-id",
      "arguments": "{\"libraryName\":\"Next.js\",\"query\":\"Find the Next.js documentation\"}"
    }
  }'
```

Tool names and argument schemas come from the registered MCP server. See [MCP tool execution](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md) for the API contract and [MCP filtering](by-subject/bifrost/mcp/bifrost-mcp-filtering.md) for permissions.

The same correlation headers apply when a Bifrost LLM request automatically executes permitted MCP tools. Configure [automatic tool execution](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md) only for the tools your workflow needs.
