---
title: "Retries & Fallbacks: Implementation"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Retries & Fallbacks: Implementation."
relates_to: ["bifrost-features-retries-and-fallbacks", "bifrost-features-retries-and-fallbacks-4", "bifrost-features-retries-and-fallbacks-6"]
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Retries & Fallbacks: Implementation.

## Implementation

<Tabs group="fallbacks">
  <Tab title="Gateway">
    Pass a `fallbacks` array in the request body. Each entry specifies a `provider/model` string:

    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "openai/gpt-4o-mini",
        "messages": [
          {
            "role": "user",
            "content": "Explain quantum computing in simple terms"
          }
        ],
        "fallbacks": [
          "anthropic/claude-3-5-sonnet-20241022",
          "bedrock/anthropic.claude-3-sonnet-20240229-v1:0"
        ],
        "max_tokens": 1000,
        "temperature": 0.7
      }'
    ```

    The response `extra_fields.provider` tells you which provider actually served the request:

    ```json theme={null}
    {
      "id": "chatcmpl-123",
      "object": "chat.completion",
      "choices": [
        {
          "index": 0,
          "message": {
            "role": "assistant",
            "content": "Quantum computing is like having a super-powered calculator..."
          },
          "finish_reason": "stop"
        }
      ],
      "usage": {
        "prompt_tokens": 12,
        "completion_tokens": 150,
        "total_tokens": 162
      },
      "extra_fields": {
        "provider": "anthropic",
        "latency": 1.2
      }
    }
    ```
  </Tab>

## Implementation (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    package main

    import (
        "context"
        "fmt"
        "github.com/maximhq/bifrost"
        "github.com/maximhq/bifrost/core/schemas"
    )

    func chatWithFallbacks(client *bifrost.Bifrost) {
        ctx := context.Background()

        response, err := client.ChatCompletionRequest(
            schemas.NewBifrostContext(ctx, schemas.NoDeadline),
            &schemas.BifrostChatRequest{
                Provider: schemas.OpenAI,
                Model:    "gpt-4o-mini",
                Input: []schemas.ChatMessage{
                    {
                        Role: schemas.ChatMessageRoleUser,
                        Content: &schemas.ChatMessageContent{
                            ContentStr: bifrost.Ptr("Explain quantum computing in simple terms"),
                        },
                    },
                },
                // Fallback chain: OpenAI → Anthropic → Bedrock
                Fallbacks: []schemas.Fallback{
                    {Provider: schemas.Anthropic, Model: "claude-3-5-sonnet-20241022"},
                    {Provider: schemas.Bedrock, Model: "anthropic.claude-3-sonnet-20240229-v1:0"},
                },
                Params: &schemas.ChatParameters{
                    MaxCompletionTokens: bifrost.Ptr(1000),
                    Temperature:         bifrost.Ptr(0.7),
                },
            },
        )

        if err != nil {
            fmt.Printf("All providers failed: %v\n", err)
            return
        }

        fmt.Printf("Response from %s: %s\n",
            response.ExtraFields.Provider,
            *response.Choices[0].BifrostNonStreamResponseChoice.Message.Content.ContentStr)
    }
    ```
  </Tab>
</Tabs>

***
