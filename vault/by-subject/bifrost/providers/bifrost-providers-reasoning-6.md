---
title: "Reasoning: Gemini (cont. 3)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Reasoning: Gemini (cont. 3)."
relates_to: ["bifrost-providers-reasoning", "bifrost-providers-reasoning-5", "bifrost-providers-reasoning-7"]
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Reasoning: Gemini (cont. 3).

## Gemini (cont. 3)

<Tabs>
  <Tab title="Response (JSON)">
    ```json theme={null}
    // Gemini Response
    {
      "candidates": [{
        "content": {
          "parts": [
            {
              "thought": true,
              "text": "Analyzing the problem..."
            },
            {
              "text": "The answer is 42."
            }
          ]
        }
      }]
    }

    // Bifrost Response
    {
      "choices": [{
        "message": {
          "content": "The answer is 42.",
          "reasoning": "Analyzing the problem...",
          "reasoning_details": [{
            "index": 0,
            "type": "text",
            "text": "Analyzing the problem..."
          }]
        }
      }]
    }
    ```
  </Tab>

  <Tab title="Response (Go)">
    ```go theme={null}
    // After calling Bifrost Chat Completions with Gemini
    resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), chatReq)
    if err != nil {
      log.Fatal(err)
    }

    // Extract reasoning from response
    choice := resp.Choices[0]
    message := choice.Message

    // Access combined reasoning text
    fmt.Printf("Reasoning: %s\n", message.Reasoning)

    // Access detailed reasoning blocks
    for i, details := range message.ReasoningDetails {
      if details.Type == "text" {
        fmt.Printf("Thinking block %d:\n%s\n", i, details.Text)
      }
    }

    // Access final answer
    fmt.Printf("Answer:\n%s\n", message.Content)
    ```
  </Tab>
</Tabs>

#### Conversion Summary

**Bifrost → Gemini (Request)**:

## Gemini (cont. 4)

| Input | Gemini 2.5 | Gemini 3.0+ | Note |
| - | - | - | - |
| `max_tokens: 4096` | `thinking_budget: 4096` | `thinking_budget: 4096` | Direct pass-through |
| `max_tokens: -1` | `thinking_budget: -1` | `thinking_budget: -1` | Dynamic budget |
| `max_tokens: 0` | `thinking_budget: 0` | `thinking_budget: 0` | Disabled |
| `effort: "high"` only | `thinking_budget: 3482`\* | `thinking_level: "high"` | Estimated or native |
| `effort: "medium"` only | `thinking_budget: 2330`\* | `thinking_level: "medium"` or `"high"`\*\* | Estimated or native |
| Both `effort` + `max_tokens` | Uses `max_tokens` | Uses `max_tokens` | Priority rule |

\* Assumes `max_completion_tokens: 8192` (default), uses estimation formula\
\*\* Pro models convert `"medium"` to `"high"`

**Gemini → Bifrost (Response)**:

| Gemini Field | Bifrost Field | Conversion |
| - | - | - |
| `thinking_budget` | `reasoning.max_tokens` | Direct mapping |
| `thinking_level` | `reasoning.effort` | Level → effort mapping |
| `thought: true` parts | `reasoning_details[]` | Array of reasoning blocks |

**Code References**:

* `core/providers/gemini/utils.go` (Chat Completions)
* `core/providers/gemini/responses.go` (Responses API)
* `core/providers/gemini/types.go` (Constants)

***

## Two Reasoning Methods: Effort vs. Max Tokens

Bifrost supports two distinct reasoning models across different providers:

## Reasoning Model Types

| Model | Providers | Request Field | Native Format |
| - | - | - | - |
| **Effort-Based** | OpenAI, AWS Bedrock Nova | `reasoning.effort` | `reasoning_effort` (Chat) / `effort` (Responses) |
| **Max-Tokens-Based** | Anthropic, Cohere, Gemini | `reasoning.max_tokens` | `thinking.budget_tokens` |

**Important**: Both effort and max\_tokens can be specified in a single request. Bifrost uses a **priority hierarchy** to determine which field is used.
