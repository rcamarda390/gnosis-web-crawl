---
title: "Tool Execution: End-to-End Example (cont. 1)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/tool-execution.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Tool Execution: End-to-End Example (cont. 1)."
relates_to: ["bifrost-mcp-tool-execution", "bifrost-mcp-tool-execution-3"]
---

# Tool Execution

> Source: https://docs.getbifrost.ai/mcp/tool-execution.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Tool Execution: End-to-End Example (cont. 1).

## End-to-End Example (cont. 1)

    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "openai/gpt-4o",
        "messages": [
          {
            "role": "user",
            "content": "List files in the current directory"
          },
          {
            "role": "assistant",
            "content": null,
            "tool_calls": [{
              "id": "call_xyz789",
              "type": "function",
              "function": {
                "name": "filesystem_list_directory",
                "arguments": "{\"path\": \".\"}"
              }
            }]
          },
          {
            "role": "tool",
            "content": "[\"config.json\", \"main.go\", \"README.md\"]",
            "tool_call_id": "call_xyz789"
          }
        ]
      }'
    ```

    **Final response:**

    ```json theme={null}
    {
      "choices": [{
        "message": {
          "role": "assistant",
          "content": "The current directory contains 3 files:\n\n1. **config.json** - Configuration file\n2. **main.go** - Go source file\n3. **README.md** - Documentation"
        },
        "finish_reason": "stop"
      }]
    }
    ```
  </Tab>

## End-to-End Example (cont. 2)

  <Tab title="Go SDK">
    ```go theme={null}
    package main

    import (
        "context"
        "fmt"
        bifrost "github.com/maximhq/bifrost/core"
        "github.com/maximhq/bifrost/core/schemas"
    )

    func main() {
        // Initialize Bifrost with MCP (see Connecting to Servers)
        client, _ := bifrost.Init(context.Background(), config)

        // Step 1: Send initial request
        firstMessage := schemas.ChatMessage{
            Role: schemas.ChatMessageRoleUser,
            Content: schemas.ChatMessageContent{
                ContentStr: bifrost.Ptr("List files in the current directory"),
            },
        }

        request := &schemas.BifrostChatRequest{
            Provider: schemas.OpenAI,
            Model:    "gpt-4o",
            Input:    []schemas.ChatMessage{firstMessage},
        }

        response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), request)
        if err != nil {
            panic(err)
        }

        // Build conversation history
        history := []schemas.ChatMessage{firstMessage}

        // Step 2: Process tool calls
        if response.Choices[0].Message.ToolCalls != nil {
            assistantMessage := response.Choices[0].Message
            history = append(history, assistantMessage)

            for _, toolCall := range *assistantMessage.ToolCalls {
                fmt.Printf("Tool requested: %s\n", *toolCall.Function.Name)

                // YOUR APPROVAL LOGIC HERE
                // - Validate arguments
                // - Check permissions
                // - Get user confirmation if needed

                // Step 3: Execute the tool
                toolResult, err := client.ExecuteChatMCPTool(context.Background(), toolCall)
                if err != nil {
                    fmt.Printf("Tool execution failed: %v\n", err)
                    continue
                }

                fmt.Printf("Tool result: %s\n", *toolResult.Content.ContentStr)
                history = append(history, *toolResult)
            }
        }

        // Step 4: Continue conversation with results
        finalRequest := &schemas.BifrostChatRequest{
            Provider: schemas.OpenAI,
            Model:    "gpt-4o",
            Input:    history,
        }

        finalResponse, err := client.ChatCompletionRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), finalRequest)
        if err != nil {
            panic(err)
        }

        fmt.Printf("Final response: %s\n", *finalResponse.Choices[0].Message.Content.ContentStr)
    }
    ```

## End-to-End Example (cont. 3)

  </Tab>
</Tabs>

***
