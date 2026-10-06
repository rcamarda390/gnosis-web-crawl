---
title: "Agent Mode (Auto-Execution): Custom Request ID Management"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/agent-mode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Agent Mode (Auto-Execution): Custom Request ID Management."
relates_to: ["bifrost-mcp-agent-mode", "bifrost-mcp-agent-mode-3"]
---

# Agent Mode (Auto-Execution)

> Source: https://docs.getbifrost.ai/mcp/agent-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Agent Mode (Auto-Execution): Custom Request ID Management.

## Custom Request ID Management

For complex workflows, track each iteration with unique request IDs:

```go theme={null}
mcpConfig := &schemas.MCPConfig{
    ToolManagerConfig: &schemas.MCPToolManagerConfig{
        MaxAgentDepth: 10,
    },
    FetchNewRequestIDFunc: func(ctx context.Context) string {
        // Called before each LLM invocation
        baseID := ctx.Value(schemas.BifrostContextKeyRequestID).(string)
        iterationNum := ctx.Value("iteration").(int)
        return fmt.Sprintf("%s-iter-%d", baseID, iterationNum)
    },
}
```

This enables:

* Audit trail of intermediate steps
* Correlation of tool executions to iterations
* Detailed observability for agent behavior

## Parallel vs Sequential Execution

**Auto-executable tools** run in parallel for performance:

```
Iteration N:
  ├─ Execute tool_1 ───┐
  ├─ Execute tool_2 ───┼─── Parallel (simultaneous)
  └─ Execute tool_3 ───┘
        ↓
  Collect results → Feed to next iteration
```

**Non-auto-executable tools** return immediately:

```
Iteration N:
  Auto tools executed in parallel
  Non-auto tools returned in response
  Application reviews & approves non-auto tools
  Application calls execute endpoint manually
  Results fed back in next iteration
```

## Response Format in Agent Mode

When Agent Mode finds mixed auto/non-auto tools:

```json theme={null}
{
  "choices": [{
    "message": {
      "role": "assistant",
      "content": "Executed tools: filesystem_list_directory returned [...]",
      "tool_calls": [{
        "id": "call_abc",
        "type": "function",
        "function": {
          "name": "filesystem_write_file",
          "arguments": "..."
        }
      }]
    },
    "finish_reason": "stop"
  }]
}
```

The `content` field contains JSON summary of executed tool results. The `tool_calls` array contains only non-auto-executable tools.

***

## Next Steps

<CardGroup cols={2}>
  <Card title="Code Mode" icon="code" href="./code-mode">
    Let AI write code to orchestrate multiple tools
  </Card>

  <Card title="Tool Filtering" icon="filter" href="./filtering">
    Control tool availability per request
  </Card>
</CardGroup>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
