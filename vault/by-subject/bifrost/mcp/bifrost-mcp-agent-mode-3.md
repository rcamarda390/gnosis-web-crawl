---
title: "Agent Mode (Auto-Execution): Parallel Execution"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/agent-mode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Agent Mode (Auto-Execution): Parallel Execution."
relates_to: ["bifrost-mcp-agent-mode", "bifrost-mcp-agent-mode-2", "bifrost-mcp-agent-mode-4"]
---

# Agent Mode (Auto-Execution)

> Source: https://docs.getbifrost.ai/mcp/agent-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Agent Mode (Auto-Execution): Parallel Execution.

## Parallel Execution

Auto-executable tools are executed **in parallel** for performance:

```mermaid theme={null}
graph TD
    Start["<b>LLM returns tools</b><br/>[tool_1, tool_2, tool_3]<br/><i>all auto-executable</i>"]

    Tool1["Execute tool_1"]
    Tool2["Execute tool_2"]
    Tool3["Execute tool_3"]

    Collect["<b>Collect Results</b><br/>Continue to next LLM call"]

    Start --> Tool1
    Start --> Tool2
    Start --> Tool3

    Tool1 --> Collect
    Tool2 --> Collect
    Tool3 --> Collect

    style Start fill:#FFF3E0,stroke:#BF360C,stroke-width:2.5px,color:#1A1A1A
    style Tool1 fill:#E3F2FD,stroke:#0D47A1,stroke-width:2.5px,color:#1A1A1A
    style Tool2 fill:#E3F2FD,stroke:#0D47A1,stroke-width:2.5px,color:#1A1A1A
    style Tool3 fill:#E3F2FD,stroke:#0D47A1,stroke-width:2.5px,color:#1A1A1A
    style Collect fill:#E8F5E9,stroke:#1B5E20,stroke-width:2.5px,color:#1A1A1A
```

## Mixed Auto/Non-Auto Tools

When a response contains both auto-executable and non-auto-executable tools:

1. Auto-executable tools are executed first
2. The response is returned with:
   * A text `content` field containing the executed tool results as JSON
   * Pending non-auto-executable tool calls in `tool_calls`
   * `finish_reason` set to `"stop"`

```json theme={null}
{
  "choices": [{
    "index": 0,
    "finish_reason": "stop",
    "message": {
      "role": "assistant",
      "content": "The Output from allowed tools calls is - {\"filesystem_list_directory\":\"[\\\"file1.go\\\", \\\"file2.go\\\"]\"}\n\nNow I shall call these tools next...",
      "tool_calls": [{
        "id": "call_pending",
        "type": "function",
        "function": {
          "name": "filesystem_write_file",
          "arguments": "{\"path\": \"output.txt\", \"content\": \"...\"}"
        }
      }]
    }
  }]
}
```

<Note>
  The `content` field contains a JSON summary of executed tool results. The `tool_calls` array contains only the non-auto-executable tools that require your approval. The `finish_reason` is set to `"stop"` to exit the agent loop.
</Note>

Your application then:

1. Parse the `content` field to see what was already executed
2. Review the pending non-auto-executable tools in `tool_calls`
3. Execute or reject them manually
4. Continue the conversation with results

***

## Security Considerations

<Warning>
  Be careful which tools you mark as auto-executable. Dangerous operations like `write_file`, `delete_file`, `execute_command` should typically require human approval.
</Warning>

### Recommended Patterns

**Safe for Auto-Execute:**

* Read operations (`read_file`, `list_directory`)
* Search/query operations (`search`, `fetch_url`)
* Non-destructive information gathering

**Require Human Approval:**

* Write operations (`write_file`, `create_file`)
* Delete operations (`delete_file`, `delete_record`)
* Execute operations (`run_command`, `execute_script`)
* Operations with side effects (sending emails, making purchases)

### Example: Safe Configuration

```json theme={null}
{
  "tools_to_execute": ["*"],
  "tools_to_auto_execute": [
    "read_file",
    "list_directory",
    "search",
    "get_weather"
  ]
}
```

***

## Tool Execution Timeout

Individual tool executions are bounded by `tool_execution_timeout`:

* **Default**: 30 seconds
* If a tool exceeds the timeout, an error result is returned
* The agent loop continues with the error result

```json theme={null}
{
  "tool_manager_config": {
    "tool_execution_timeout": "60s"
  }
}
```

***

## Iteration Tracking

When Agent Mode executes, each iteration through the LLM and tool execution cycle increments a counter. You can track this for logging and debugging:

```go theme={null}
// During iteration 1 -> Request made with max_tokens adjustment
// Tool results collected and added to history
// During iteration 2 -> Another LLM call with history
// Process continues until no more tool calls or max_agent_depth reached
```

The `max_agent_depth` setting controls maximum iterations:

* **Default:** 10
* **Range:** 1-50 (configurable)
* When reached, current response returned as-is (may contain pending tool calls)
