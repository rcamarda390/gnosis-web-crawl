---
title: "Reasoning: Example 3: Both fields provided (priority used)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Reasoning: Example 3: Both fields provided (priority used)."
relates_to: ["bifrost-providers-reasoning", "bifrost-providers-reasoning-9", "bifrost-providers-reasoning-11"]
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Reasoning: Example 3: Both fields provided (priority used).

## Example 3: Both fields provided (priority used)

<Tabs>
  <Tab title="JSON">
    **Input**:

    ```json theme={null}
    {
      "model": "anthropic/claude-3-5-sonnet",
      "max_completion_tokens": 4096,
      "reasoning": {
        "effort": "medium",
        "max_tokens": 2500
      }
    }
    ```

    **Logic for Max-Tokens-Based Provider**:

    1. Check: Is `max_tokens` provided? → **YES**
    2. Use `max_tokens` directly (ignore `effort`)
    3. Validate: `2500 >= 1024`? → **YES**

    **Anthropic Request Generated**:

    ```json theme={null}
    {
      "thinking": {
        "type": "enabled",
        "budget_tokens": 2500
      }
    }
    ```

    **Note**: The `effort: "medium"` is completely ignored because `max_tokens` takes priority.
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    import "github.com/maximhq/bifrost/core/schemas"

    // Using Bifrost Go SDK with BOTH effort and max_tokens
    chatReq := &schemas.BifrostChatRequest{
      Provider: schemas.Anthropic,
      Model:    "claude-3-5-sonnet-20241022",
      Input:    messages,
      Params: &schemas.ChatParameters{
        MaxCompletionTokens: schemas.Ptr(4096),
        Reasoning: &schemas.ChatReasoning{
          Effort:    schemas.Ptr("medium"),   // Provided but ignored
          MaxTokens: schemas.Ptr(2500),       // This takes priority
        },
      },
    }

    // Bifrost Priority Logic:
    // 1. For max-tokens-based providers (Anthropic):
    //    → Check if max_tokens is provided? YES
    //    → Use it directly: 2500
    //    → Ignore effort: "medium"
    //    → Validate: 2500 >= 1024? YES ✓
    // 2. Send to Anthropic with budget_tokens: 2500

    // Result: effort is completely ignored, max_tokens is used
    ```
  </Tab>
</Tabs>

***

## Response Format

### Bifrost Standard Response

All providers return reasoning in a normalized `reasoning_details` array:

```json theme={null}
{
  "choices": [{
    "message": {
      "role": "assistant",
      "content": "Final response text",
      "reasoning_details": [
        {
          "index": 0,
          "type": "text",
          "text": "Step-by-step reasoning content...",
          "signature": "optional_signature_for_verification"
        }
      ]
    }
  }]
}
```

### Reasoning Details Fields

| Field | Type | Description | Present In |
| - | - | - | - |
| `index` | `int` | Position in reasoning sequence | All |
| `type` | `string` | Content type (`text`, `encrypted`, `summary`) | All |
| `text` | `string` | Reasoning content | Chat Completions |
| `summary` | `string` | Reasoning summary | Responses API |
| `signature` | `string` | Cryptographic signature for verification | Anthropic, Bedrock |

### Type Mappings

| Reasoning Type | When Used | Source |
| - | - | - |
| `reasoning.text` | Direct thinking/reasoning content | Anthropic, Gemini, Bedrock |
| `reasoning.encrypted` | Signature-verified reasoning | Anthropic, Bedrock Nova |
| `reasoning.summary` | Summarized reasoning (Responses API) | All providers |

<Note>
  **OpenAI Implementation**: OpenAI (both Chat Completions and Responses API) is effort-based, following the standard priority logic: if `effort` is provided, it's used directly; if only `max_tokens` is provided, effort is estimated from it. The `max_tokens` field is then cleared before JSON serialization via `MarshalJSON` (`core/providers/openai/types.go:383-453`), since OpenAI's APIs don't accept it.
</Note>

***
