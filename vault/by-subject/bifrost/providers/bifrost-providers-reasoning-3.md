---
title: "Reasoning: Anthropic (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Reasoning: Anthropic (cont. 1)."
relates_to: ["bifrost-providers-reasoning", "bifrost-providers-reasoning-2", "bifrost-providers-reasoning-4"]
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Reasoning: Anthropic (cont. 1).

## Anthropic (cont. 1)

  <Tab title="Response Conversion (Go)">
    ```go theme={null}
    // After calling Bifrost Chat Completions with reasoning
    resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), chatReq)
    if err != nil {
      log.Fatal(err)
    }

    // Extract reasoning from response
    choice := resp.Choices[0]
    message := choice.Message

    // Access combined reasoning text
    reasoningText := message.Reasoning

    // Access detailed reasoning blocks
    for i, details := range message.ReasoningDetails {
      fmt.Printf("Block %d: %s\n", i, details.Text)
      if details.Signature != "" {
        fmt.Printf("  Signature: %s\n", details.Signature)
      }
    }
    ```
  </Tab>
</Tabs>

**Conversion Rules**:

| Bifrost | Anthropic | Notes |
| - | - | - |
| `reasoning.effort` | `thinking.type` | Always mapped to `"enabled"` |
| `reasoning.max_tokens` | `thinking.budget_tokens` | Token budget for reasoning |

<Warning>
  **Critical Constraint**: Anthropic requires `reasoning.max_tokens >= 1024`. Requests with lower values will **fail with an error**.
</Warning>

**Dynamic Budget Handling**:

| Input Value | Converted To |
| - | - |
| `-1` (dynamic) | `1024` (minimum default) |
| `< 1024` | **Error** |
| `>= 1024` | Pass-through |

**Code Reference**: `core/providers/anthropic/chat.go:104-134`

***

## Bedrock (Anthropic Models)

Bedrock uses the same structure as Anthropic for Claude models.

<Tabs>
  <Tab title="Request (JSON)">
    ```json theme={null}
    // Bifrost Request
    {
      "reasoning": {
        "effort": "high",
        "max_tokens": 4096
      }
    }

    // Bedrock Request (for Anthropic/Claude models)
    {
      "additionalModelRequestFields": {
        "reasoning_config": {
          "type": "enabled",
          "budget_tokens": 4096
        }
      }
    }
    ```
  </Tab>

  <Tab title="Request (Go)">
    ```go theme={null}
    // Using Bifrost Go SDK with Bedrock provider
    chatReq := &schemas.BifrostChatRequest{
      Provider: schemas.Bedrock,
      Model:    "us.anthropic.claude-3-5-sonnet-20241022-v2:0",
      Input:    messages,
      Params: &schemas.ChatParameters{
        MaxCompletionTokens: schemas.Ptr(4096),
        Reasoning: &schemas.ChatReasoning{
          MaxTokens: schemas.Ptr(4096), // Bedrock Anthropic native field
        },
      },
    }

    // Bifrost converts to Bedrock format with reasoning_config
    ```
  </Tab>
</Tabs>

<Note>
  The same 1024 minimum token budget constraint applies to Bedrock Anthropic models. Attempts to set `max_tokens` below 1024 will result in an error.
</Note>

**Code Reference**: `core/providers/bedrock/utils.go:34-47`

***
