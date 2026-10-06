---
title: "Reasoning: Bedrock (Nova Models)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Reasoning: Bedrock (Nova Models)."
relates_to: ["bifrost-providers-reasoning", "bifrost-providers-reasoning-3", "bifrost-providers-reasoning-5"]
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Reasoning: Bedrock (Nova Models).

## Bedrock (Nova Models)

Bedrock Nova models use an effort-based approach similar to OpenAI.

<Tabs>
  <Tab title="Request Conversion (JSON)">
    ```json theme={null}
    // Bifrost Request
    {
      "reasoning": {
        "effort": "high",
        "max_tokens": 4096
      }
    }

    // Bedrock Request (for Nova models)
    {
      "additionalModelRequestFields": {
        "reasoningConfig": {
          "type": "enabled",
          "maxReasoningEffort": "high"
        }
      }
    }
    ```
  </Tab>

  <Tab title="Request Conversion (Go)">
    ```go theme={null}
    // Using Bifrost Go SDK with Bedrock Nova
    chatReq := &schemas.BifrostChatRequest{
      Provider: schemas.Bedrock,
      Model:    "us.amazon.nova-pro-v1:0",
      Input:    messages,
      Params: &schemas.ChatParameters{
        MaxCompletionTokens: schemas.Ptr(4096),
        Reasoning: &schemas.ChatReasoning{
          Effort: schemas.Ptr("high"), // Nova native field
        },
      },
    }

    // Bifrost converts to Bedrock Nova format:
    // reasoningConfig: {
    //   type: "enabled",
    //   maxReasoningEffort: "high"
    // }
    ```
  </Tab>

  <Tab title="Effort Levels">
    | Bifrost Effort | Nova Effort | Configuration |
    | - | - | - |
    | `minimal`, `low` | `"low"` | Normal parameters allowed |
    | `medium` | `"medium"` | Normal parameters allowed |
    | `high` | `"high"` | Clears `maxTokens`, `temperature`, `topP` |
  </Tab>
</Tabs>

**Key Differences from Anthropic**:

* No minimum token budget constraint
* Uses effort levels instead of token budgets
* High effort mode automatically clears conflicting parameters

**Code Reference**: `core/providers/bedrock/utils.go:48-89`

***

## Gemini

Gemini uses `thinking_config` with dual support for both token budgets and effort levels, depending on the model version.

#### Model Version Support

| Gemini Version | `thinkingBudget` | `thinkingLevel` | Notes |
| - | - | - | - |
| **2.5+** | ✅ | ❌ | Budget-only models |
| **3.0+** | ✅ | ✅ | Support both budget and level |

<Warning>
  **Important**: Only ONE parameter (`thinkingBudget` or `thinkingLevel`) should be sent to Gemini at a time. When both `reasoning.max_tokens` and `reasoning.effort` are provided in a Bifrost request, `max_tokens` takes priority and is converted to `thinkingBudget`.
</Warning>

#### Priority Rules

When both `reasoning.max_tokens` and `reasoning.effort` are present:

```
1. If max_tokens is provided → USE thinkingBudget (ignores effort)
2. Else if effort is provided:
   - Gemini 3.0+ → USE thinkingLevel (more native)
   - Gemini 2.5 → CONVERT effort to thinkingBudget
3. Else → disable reasoning
```

<Tabs>
  <Tab title="Budget Priority (JSON)">
    ```json theme={null}
    // Bifrost Request - Both fields provided
    {
      "model": "gemini-3.0-flash",
      "reasoning": {
        "effort": "high",        // Ignored
        "max_tokens": 4096      // Takes priority
      }
    }

    // Gemini 3.0+ Request - Only budget sent
    {
      "generation_config": {
        "thinking_config": {
          "include_thoughts": true,
          "thinking_budget": 4096
        }
      }
    }
    ```
  </Tab>

  <Tab title="Effort to Level (Gemini 3.0+)">
    ```json theme={null}
    // Bifrost Request - Effort only
    {
      "model": "gemini-3.0-flash",
      "reasoning": {
        "effort": "high"
      }
    }

    // Gemini 3.0+ Request - Converted to level
    {
      "generation_config": {
        "thinking_config": {
          "include_thoughts": true,
          "thinking_level": "high"
        }
      }
    }
    ```
  </Tab>
