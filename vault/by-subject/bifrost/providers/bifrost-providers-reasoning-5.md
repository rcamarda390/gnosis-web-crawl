---
title: "Reasoning: Gemini (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Reasoning: Gemini (cont. 1)."
relates_to: ["bifrost-providers-reasoning", "bifrost-providers-reasoning-4", "bifrost-providers-reasoning-6"]
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Reasoning: Gemini (cont. 1).

## Gemini (cont. 1)

  <Tab title="Effort to Budget (Gemini 2.5)">
    ```json theme={null}
    // Bifrost Request - Effort only
    {
      "model": "gemini-2.5-flash",
      "max_completion_tokens": 4096,
      "reasoning": {
        "effort": "high"
      }
    }

    // Gemini 2.5 Request - Converted to budget
    // Calculation: 1024 + (0.80 × (4096 - 1024)) = 3482
    {
      "generation_config": {
        "thinking_config": {
          "include_thoughts": true,
          "thinking_budget": 3482
        }
      }
    }
    ```
  </Tab>
</Tabs>

#### Model-Specific Level Conversions

Gemini Pro models have stricter constraints on thinking levels:

| Bifrost Effort | Non-Pro Models | Pro Models | Notes |
| - | - | - | - |
| `"none"` | Empty string | Empty string | Disables thinking |
| `"minimal"` | `"minimal"` | `"low"` | Pro doesn't support minimal |
| `"low"` | `"low"` | `"low"` | Supported on all |
| `"medium"` | `"medium"` | `"high"` | Pro doesn't support medium |
| `"high"` | `"high"` | `"high"` | Supported on all |

**Example**:

```go theme={null}
// For "gemini-3.0-flash-thinking-exp" (non-Pro)
effort: "medium" → thinkingLevel: "medium"

// For "gemini-3.0-pro" (Pro model)
effort: "medium" → thinkingLevel: "high"  // Converted up
```

#### Special Values

| Value | Field | Behavior | Use Case |
| - | - | - | - |
| `0` | `max_tokens` | `thinking_budget: 0`, `include_thoughts: false` | Explicitly disable reasoning |
| `-1` | `max_tokens` | `thinking_budget: -1` | **Dynamic budget** (Gemini decides) |
| `"none"` | `effort` | `thinking_budget: 0`, `include_thoughts: false` | Disable reasoning |

<Tabs>
  <Tab title="Dynamic Budget (JSON)">
    ```json theme={null}
    // Bifrost Request - Dynamic budget
    {
      "reasoning": {
        "max_tokens": -1
      }
    }

    // Gemini Request - Sent as-is
    {
      "generation_config": {
        "thinking_config": {
          "include_thoughts": true,
          "thinking_budget": -1
        }
      }
    }
    ```
  </Tab>

## Gemini (cont. 2)

  <Tab title="Disable Reasoning (JSON)">
    ```json theme={null}
    // Bifrost Request - Method 1
    {
      "reasoning": {
        "max_tokens": 0
      }
    }

    // Bifrost Request - Method 2
    {
      "reasoning": {
        "effort": "none"
      }
    }

    // Gemini Request - Both become
    {
      "generation_config": {
        "thinking_config": {
          "include_thoughts": false,
          "thinking_budget": 0
        }
      }
    }
    ```
  </Tab>

  <Tab title="Go SDK Examples">
    ```go theme={null}
    // Using Bifrost Go SDK with Gemini
    // Example 1: Dynamic budget
    chatReq := &schemas.BifrostChatRequest{
      Provider: schemas.Gemini,
      Model:    "gemini-2.0-flash-thinking-exp-1219",
      Input:    messages,
      Params: &schemas.ChatParameters{
        MaxCompletionTokens: schemas.Ptr(4096),
        Reasoning: &schemas.ChatReasoning{
          MaxTokens: schemas.Ptr(-1), // Let Gemini decide
        },
      },
    }

    // Example 2: Effort-based for Gemini 3.0+
    chatReq := &schemas.BifrostChatRequest{
      Provider: schemas.Gemini,
      Model:    "gemini-3.0-flash",
      Input:    messages,
      Params: &schemas.ChatParameters{
        MaxCompletionTokens: schemas.Ptr(4096),
        Reasoning: &schemas.ChatReasoning{
          Effort: schemas.Ptr("high"), // Converts to thinkingLevel
        },
      },
    }

    // Example 3: Budget-based (all versions)
    chatReq := &schemas.BifrostChatRequest{
      Provider: schemas.Gemini,
      Model:    "gemini-2.5-flash",
      Input:    messages,
      Params: &schemas.ChatParameters{
        MaxCompletionTokens: schemas.Ptr(4096),
        Reasoning: &schemas.ChatReasoning{
          MaxTokens: schemas.Ptr(3000), // Direct budget
        },
      },
    }
    ```
  </Tab>
</Tabs>

#### Response Conversion
