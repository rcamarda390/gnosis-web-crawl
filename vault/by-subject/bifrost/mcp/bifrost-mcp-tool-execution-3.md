---
title: "Tool Execution: Response Formats"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/tool-execution.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Tool Execution: Response Formats."
relates_to: ["bifrost-mcp-tool-execution", "bifrost-mcp-tool-execution-2", "bifrost-mcp-tool-execution-4"]
---

# Tool Execution

> Source: https://docs.getbifrost.ai/mcp/tool-execution.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Tool Execution: Response Formats.

## Response Formats

Bifrost supports two API formats for tool execution:

### Chat Format (Default)

Use `?format=chat` or omit the parameter:

```bash theme={null}
POST /v1/mcp/tool/execute?format=chat
```

**Request:**

```json theme={null}
{
  "id": "call_xyz789",
  "type": "function",
  "function": {
    "name": "filesystem_read_file",
    "arguments": "{\"path\": \"config.json\"}"
  }
}
```

**Response:**

```json theme={null}
{
  "role": "tool",
  "content": "{\"key\": \"value\"}",
  "tool_call_id": "call_xyz789"
}
```

### Responses Format

Use `?format=responses` for the Responses API format:

```bash theme={null}
POST /v1/mcp/tool/execute?format=responses
```

**Request:**

```json theme={null}
{
  "type": "function_call_output",
  "call_id": "call_xyz789",
  "name": "filesystem_read_file",
  "arguments": "{\"path\": \"config.json\"}"
}
```

**Response:**

```json theme={null}
{
  "type": "function_call_output",
  "call_id": "call_xyz789",
  "output": "{\"key\": \"value\"}"
}
```

***

## Multiple Tool Calls

LLMs often request multiple tools in a single response. Execute them in sequence or parallel:

<Tabs>
  <Tab title="Sequential">
    ```go theme={null}
    for _, toolCall := range *response.Choices[0].Message.ToolCalls {
        result, err := client.ExecuteChatMCPTool(ctx, toolCall)
        if err != nil {
            // Handle error
            continue
        }
        history = append(history, *result)
    }
    ```
  </Tab>

  <Tab title="Parallel">
    ```go theme={null}
    toolCalls := *response.Choices[0].Message.ToolCalls
    results := make([]*schemas.ChatMessage, len(toolCalls))
    var wg sync.WaitGroup

    for i, toolCall := range toolCalls {
        wg.Add(1)
        go func(idx int, tc schemas.ChatAssistantMessageToolCall) {
            defer wg.Done()
            result, err := client.ExecuteChatMCPTool(ctx, tc)
            if err == nil {
                results[idx] = result
            }
        }(i, toolCall)
    }

    wg.Wait()

    for _, result := range results {
        if result != nil {
            history = append(history, *result)
        }
    }
    ```
  </Tab>
</Tabs>

***

## Error Handling

Tool execution can fail for various reasons:

```go theme={null}
result, err := client.ExecuteChatMCPTool(ctx, toolCall)
if err != nil {
    switch {
    case errors.Is(err, context.DeadlineExceeded):
        // Tool execution timed out
    case strings.Contains(err.Error(), "tool not found"):
        // Tool doesn't exist or client disconnected
    case strings.Contains(err.Error(), "not allowed"):
        // Tool filtered out by configuration
    default:
        // Other execution error
    }
}
```

**Gateway error responses:**

```json theme={null}
{
  "error": {
    "type": "tool_execution_error",
    "message": "Tool 'filesystem_delete_file' is not allowed for this request"
  }
}
```
