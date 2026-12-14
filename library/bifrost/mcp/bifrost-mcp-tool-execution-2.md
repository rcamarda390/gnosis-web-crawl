---
title: "Tool Execution: End-to-End Example (cont. 2)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/tool-execution.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Tool Execution: End-to-End Example (cont. 2)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md
  - by-subject/bifrost/mcp/bifrost-mcp-tool-execution-3.md
---

# Tool Execution

> Source: https://docs.getbifrost.ai/mcp/tool-execution.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Tool Execution: End-to-End Example (cont. 2).

## End-to-End Example (cont. 2)

> [tab] Go SDK
>
> ```go theme={null}
> package main
>
> import (
>     "context"
>     "fmt"
>     bifrost "github.com/maximhq/bifrost/core"
>     "github.com/maximhq/bifrost/core/schemas"
> )
>
> func main() {
>     // Initialize Bifrost with MCP (see Connecting to Servers)
>     client, _ := bifrost.Init(context.Background(), config)
>
>     // Step 1: Send initial request
>     firstMessage := schemas.ChatMessage{
>         Role: schemas.ChatMessageRoleUser,
>         Content: schemas.ChatMessageContent{
>             ContentStr: bifrost.Ptr("List files in the current directory"),
>         },
>     }
>
>     request := &schemas.BifrostChatRequest{
>         Provider: schemas.OpenAI,
>         Model:    "gpt-4o",
>         Input:    []schemas.ChatMessage{firstMessage},
>     }
>
>     response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), request)
>     if err != nil {
>         panic(err)
>     }
>
>     // Build conversation history
>     history := []schemas.ChatMessage{firstMessage}
>
>     // Step 2: Process tool calls
>     if response.Choices[0].Message.ToolCalls != nil {
>         assistantMessage := response.Choices[0].Message
>         history = append(history, assistantMessage)
>
>         for _, toolCall := range *assistantMessage.ToolCalls {
>             fmt.Printf("Tool requested: %s\n", *toolCall.Function.Name)
>
>             // YOUR APPROVAL LOGIC HERE
>             // - Validate arguments
>             // - Check permissions
>             // - Get user confirmation if needed
>
>             // Step 3: Execute the tool
>             toolResult, err := client.ExecuteChatMCPTool(context.Background(), toolCall)
>             if err != nil {
>                 fmt.Printf("Tool execution failed: %v\n", err)
>                 continue
>             }
>
>             if toolResult.Content.ContentStr != nil { // nil when the tool returned images, audio or files

## End-to-End Example (cont. 3)

>                 fmt.Printf("Tool result: %s\n", *toolResult.Content.ContentStr)
>             }
>             history = append(history, *toolResult)
>         }
>     }
>
>     // Step 4: Continue conversation with results
>     finalRequest := &schemas.BifrostChatRequest{
>         Provider: schemas.OpenAI,
>         Model:    "gpt-4o",
>         Input:    history,
>     }
>
>     finalResponse, err := client.ChatCompletionRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), finalRequest)
>     if err != nil {
>         panic(err)
>     }
>
>     fmt.Printf("Final response: %s\n", *finalResponse.Choices[0].Message.Content.ContentStr)
> }
> ```

## Response Formats

Bifrost supports two API formats for tool execution:

## Chat Format (Default)

Use ?format=chat or omit the parameter:

```bash theme={null}
POST /v1/mcp/tool/execute?format=chat
```

Request:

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

Response:

```json theme={null}
{
  "role": "tool",
  "content": "{\"key\": \"value\"}",
  "tool_call_id": "call_xyz789"
}
```

## Responses Format

Use ?format=responses for the Responses API format:

```bash theme={null}
POST /v1/mcp/tool/execute?format=responses
```

Request:

```json theme={null}
{
  "type": "function_call_output",
  "call_id": "call_xyz789",
  "name": "filesystem_read_file",
  "arguments": "{\"path\": \"config.json\"}"
}
```

Response:

```json theme={null}
{
  "type": "function_call_output",
  "call_id": "call_xyz789",
  "output": "{\"key\": \"value\"}"
}
```
