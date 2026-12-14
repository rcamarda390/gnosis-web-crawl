---
title: "Agent Mode (Auto-Execution): Mixed Auto/Non-Auto Tools"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/agent-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Agent Mode (Auto-Execution): Mixed Auto/Non-Auto Tools."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-agent-mode-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-agent-mode-4.md
---

# Agent Mode (Auto-Execution)

> Source: https://docs.getbifrost.ai/mcp/agent-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Agent Mode (Auto-Execution): Mixed Auto/Non-Auto Tools.

## Mixed Auto/Non-Auto Tools

When a response contains both auto-executable and non-auto-executable tools:

1. Auto-executable tools are executed first
2. The response is returned with:
   * A text content field containing the executed tool results as JSON
   * Pending non-auto-executable tool calls in tool_calls
   * finish_reason set to "stop"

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

> [!NOTE]
>
> The content field contains a JSON summary of executed tool results. The tool_calls array contains only the non-auto-executable tools that require your approval. The finish_reason is set to "stop" to exit the agent loop.

Your application then:

1. Parse the content field to see what was already executed
2. Review the pending non-auto-executable tools in tool_calls
3. Execute or reject them manually
4. Continue the conversation with results

## Security Considerations

> [!WARNING]
>
> Be careful which tools you mark as auto-executable. Dangerous operations like write_file, delete_file, execute_command should typically require human approval.

### Recommended Patterns

Safe for Auto-Execute:

* Read operations (read_file, list_directory)
* Search/query operations (search, fetch_url)
* Non-destructive information gathering

Require Human Approval:

* Write operations (write_file, create_file)
* Delete operations (delete_file, delete_record)
* Execute operations (run_command, execute_script)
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

## Tool Execution Timeout

Individual tool executions are bounded by tool_execution_timeout:

* Default: 30 seconds
* If a tool exceeds the timeout, an error result is returned
* The agent loop continues with the error result

```json theme={null}
{
  "tool_manager_config": {
    "tool_execution_timeout": "60s"
  }
}
```

## Iteration Tracking

When Agent Mode executes, each iteration through the LLM and tool execution cycle increments a counter. You can track this for logging and debugging:

```go theme={null}
// During iteration 1 -> Request made with max_tokens adjustment
// Tool results collected and added to history
// During iteration 2 -> Another LLM call with history
// Process continues until no more tool calls or max_agent_depth reached
```

The max_agent_depth setting controls maximum iterations:

* Default: 10
* Range: 1-50 (configurable)
* When reached, current response returned as-is (may contain pending tool calls)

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
