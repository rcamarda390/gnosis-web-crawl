---
title: "Reasoning: OpenAI"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Reasoning: OpenAI."
relates_to: ["bifrost-providers-reasoning", "bifrost-providers-reasoning-3"]
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Reasoning: OpenAI.

## OpenAI

OpenAI uses effort-based reasoning only. Bifrost applies priority logic:

1. If `reasoning.effort` is provided → use it directly
2. Else if `reasoning.max_tokens` is provided → estimate effort from it
3. The `max_tokens` field is cleared before sending to OpenAI

**Conversion Examples**:

<Tabs>
  <Tab title="Effort (JSON)">
    ```json theme={null}
    // Bifrost Request (with effort)
    {
      "reasoning": {
        "effort": "high"
      }
    }

    // OpenAI Request Sent
    {
      "reasoning": {
        "effort": "high"
      }
    }
    ```
  </Tab>

  <Tab title="Effort (Go)">
    ```go theme={null}
    // Bifrost request with effort (native field)
    chatReq := &schemas.BifrostChatRequest{
    	Provider: schemas.OpenAI,
    	Model:    "gpt-4o",
    	Input:    messages,
    	Params: &schemas.ChatParameters{
    		MaxCompletionTokens: schemas.Ptr(4096),
    		Reasoning: &schemas.ChatReasoning{
    			Effort: schemas.Ptr("high"),
    		},
    	},
    }

    // OpenAI receives effort directly, max_tokens is cleared
    ```
  </Tab>

  <Tab title="Max Tokens (JSON)">
    ```json theme={null}
    // Bifrost Request (with max_tokens only)
    {
      "max_completion_tokens": 4096,
      "reasoning": {
        "max_tokens": 3000
      }
    }

    // Estimation: ratio = 3000/4096 ≈ 0.73 → "high"
    // OpenAI Request Sent
    {
      "reasoning": {
        "effort": "high"
      }
    }
    ```
  </Tab>

## OpenAI (cont. 1)

  <Tab title="Max Tokens (Go)">
    ```go theme={null}
    // Bifrost request with max_tokens only
    chatReq := &schemas.BifrostChatRequest{
    	Provider: schemas.OpenAI,
    	Model:    "gpt-4o",
    	Input:    messages,
    	Params: &schemas.ChatParameters{
    		MaxCompletionTokens: schemas.Ptr(4096),
    		Reasoning: &schemas.ChatReasoning{
    			MaxTokens: schemas.Ptr(3000),
    		},
    	},
    }

    // Bifrost estimates effort from max_tokens
    // ratio = 3000/4096 ≈ 0.73 → effort = "high"
    // OpenAI receives effort, max_tokens cleared
    ```
  </Tab>
</Tabs>

**Supported Effort Levels**: `minimal`, `low`, `medium`, `high`

<Note>
  When `minimal` is encountered, it's converted to `low` for non-OpenAI providers. OpenAI receives only: `low`, `medium`, `high`.
</Note>

***

## Anthropic

Anthropic uses a `thinking` parameter with different structure.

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

    // Anthropic Request
    {
      "thinking": {
        "type": "enabled",
        "budget_tokens": 4096
      }
    }
    ```
  </Tab>

  <Tab title="Request Conversion (Go)">
    ```go theme={null}
    // Using Bifrost Go SDK
    chatReq := &schemas.BifrostChatRequest{
      Provider: schemas.Anthropic,
      Model:    "claude-3-5-sonnet-20241022",
      Input:    messages,
      Params: &schemas.ChatParameters{
        MaxCompletionTokens: schemas.Ptr(4096),
        Reasoning: &schemas.ChatReasoning{
          MaxTokens: schemas.Ptr(4096), // Anthropic native field
        },
      },
    }

    // Bifrost converts to Anthropic format:
    // {
    //   "thinking": {
    //     "type": "enabled",
    //     "budget_tokens": 4096
    //   }
    // }
    ```
  </Tab>

  <Tab title="Response Conversion (JSON)">
    ```json theme={null}
    // Anthropic Response (content blocks)
    {
      "content": [
        {
          "type": "thinking",
          "thinking": "Let me analyze this step by step...",
          "signature": "EqoBCkgIAR..."
        },
        {
          "type": "text",
          "text": "The answer is 42."
        }
      ]
    }

    // Bifrost Response
    {
      "choices": [{
        "message": {
          "content": "The answer is 42.",
          "reasoning": "Let me analyze this step by step...",
          "reasoning_details": [{
            "index": 0,
            "type": "text",
            "text": "Let me analyze this step by step...",
            "signature": "EqoBCkgIAR..."
          }]
        }
      }]
    }
    ```
  </Tab>
