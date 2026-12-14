---
title: "Agent Mode (Auto-Execution): Parallel vs Sequential Execution"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/agent-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Agent Mode (Auto-Execution): Parallel vs Sequential Execution."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-agent-mode-3.md
---

# Agent Mode (Auto-Execution)

> Source: https://docs.getbifrost.ai/mcp/agent-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Agent Mode (Auto-Execution): Parallel vs Sequential Execution.

## Parallel vs Sequential Execution

Auto-executable tools run in parallel for performance:

```
Iteration N:
  ├─ Execute tool_1 ───┐
  ├─ Execute tool_2 ───┼─── Parallel (simultaneous)
  └─ Execute tool_3 ───┘
        ↓
  Collect results → Feed to next iteration
```

Non-auto-executable tools return immediately:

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

The content field contains JSON summary of executed tool results. The tool_calls array contains only non-auto-executable tools.

## Next Steps

> [card] [Code Mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md)
>
> Let AI write code to orchestrate multiple tools

> [card] [Tool Filtering](by-subject/bifrost/mcp/bifrost-mcp-filtering.md)
>
> Control tool availability per request
