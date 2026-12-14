---
title: "Tool Execution: Images, audio and files"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/tool-execution.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Tool Execution: Images, audio and files."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md
  - by-subject/bifrost/mcp/bifrost-mcp-tool-execution-2.md
  - by-subject/bifrost/mcp/bifrost-mcp-tool-execution-4.md
---

# Tool Execution

> Source: https://docs.getbifrost.ai/mcp/tool-execution.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Tool Execution: Images, audio and files.

## Images, audio and files

A tool that returns only text comes back as a single string, as shown above. When it also returns images, audio or files, content is a list of blocks instead:

```json theme={null}
{
  "role": "tool",
  "tool_call_id": "call_xyz789",
  "content": [
    { "type": "text", "text": "3 points" },
    { "type": "image_url", "image_url": { "url": "data:image/png;base64,iVBORw0KGgo..." } }
  ]
}
```

A tool that returns only structured data comes back as that data, as JSON text.

When the result is sent on to a model, Anthropic, Bedrock and Responses API models receive the images themselves (Responses API models receive files too). Models from other providers cannot take media in a tool result, so they receive a short note naming what the tool returned, such as [image/png, 34 KB returned by the tool, not shown].

Clients of [Bifrost's MCP server](by-subject/bifrost/mcp/bifrost-mcp-tool-hosting.md) receive each tool's result as the upstream server returned it, images, structured data and errors included, unless a plugin such as guardrails changed it.

## Multiple Tool Calls

LLMs often request multiple tools in a single response. Execute them in sequence or parallel:

> [tab] Sequential
>
> ```go theme={null}
> for _, toolCall := range *response.Choices[0].Message.ToolCalls {
>     result, err := client.ExecuteChatMCPTool(ctx, toolCall)
>     if err != nil {
>         // Handle error
>         continue
>     }
>     history = append(history, *result)
> }
> ```

> [tab] Parallel
>
> ```go theme={null}
> toolCalls := *response.Choices[0].Message.ToolCalls
> results := make([]*schemas.ChatMessage, len(toolCalls))
> var wg sync.WaitGroup
>
> for i, toolCall := range toolCalls {
>     wg.Add(1)
>     go func(idx int, tc schemas.ChatAssistantMessageToolCall) {
>         defer wg.Done()
>         result, err := client.ExecuteChatMCPTool(ctx, tc)
>         if err == nil {
>             results[idx] = result
>         }
>     }(i, toolCall)
> }
>
> wg.Wait()
>
> for _, result := range results {
>     if result != nil {
>         history = append(history, *result)
>     }
> }
> ```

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

Gateway error responses:

```json theme={null}
{
  "error": {
    "type": "tool_execution_error",
    "message": "Tool 'filesystem_delete_file' is not allowed for this request"
  }
}
```

## Tools that ask for input

Some MCP servers stop mid-call to ask for something before the tool runs, such as a question for the user. Tool execution has no user to ask, so a tool that asks fails with an error that names the server and what it asked for. This applies to POST /v1/mcp/tool/execute, [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md) and [Code Mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md).

If the server needs a step completed in the browser, such as connecting an account, the error includes the step and its URL. Complete it and call the tool again.

MCP clients connected through Bifrost's [MCP gateway](by-subject/bifrost/mcp/bifrost-mcp-overview.md) on MCP 2026-07-28 get the question instead and can answer it, when the server is on 2026-07-28 too and the client supports that kind of question. See [Multi Round-Trip Requests](by-subject/bifrost/mcp/bifrost-mcp-multi-round-trip-requests.md).
