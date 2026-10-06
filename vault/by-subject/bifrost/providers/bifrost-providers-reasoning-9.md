---
title: "Reasoning: Example 1: Estimate tokens from effort (Anthropic)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Reasoning: Example 1: Estimate tokens from effort (Anthropic)."
relates_to: ["bifrost-providers-reasoning", "bifrost-providers-reasoning-8", "bifrost-providers-reasoning-10"]
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Reasoning: Example 1: Estimate tokens from effort (Anthropic).

## Example 1: Estimate tokens from effort (Anthropic)

<Tabs>
  <Tab title="JSON">
    **Input**:

    ```json theme={null}
    {
      "model": "anthropic/claude-3-5-sonnet",
      "max_completion_tokens": 2000,
      "reasoning": {
        "effort": "high"
      }
    }
    ```

    **Conversion Process**:

    1. `effort = "high"` → `ratio = 0.80`
    2. `minBudgetTokens = 1024` (Anthropic)
    3. `maxCompletionTokens = 2000`
    4. `budget = 1024 + (0.80 × (2000 - 1024))`
    5. `budget = 1024 + (0.80 × 976)`
    6. `budget = 1024 + 780`
    7. **Result: 1804 tokens**

    **Anthropic Request Generated**:

    ```json theme={null}
    {
      "thinking": {
        "type": "enabled",
        "budget_tokens": 1804
      }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    import (
      "github.com/maximhq/bifrost/core/providers/utils"
      "github.com/maximhq/bifrost/core/schemas"
    )

    // Using Bifrost Go SDK
    chatReq := &schemas.BifrostChatRequest{
      Provider: schemas.Anthropic,
      Model:    "claude-3-5-sonnet-20241022",
      Input:    messages,
      Params: &schemas.ChatParameters{
        MaxCompletionTokens: schemas.Ptr(2000),
        Reasoning: &schemas.ChatReasoning{
          Effort: schemas.Ptr("high"), // Effort provided, max_tokens not set
        },
      },
    }

    // Bifrost automatically converts effort to budget tokens:
    // 1. Get ratio for "high": 0.80
    // 2. Calculate: 1024 + (0.80 × (2000 - 1024)) = 1804
    // 3. Send to Anthropic with budget_tokens: 1804

    // Alternatively, manually call the estimator function:
    budgetTokens, _ := utils.GetBudgetTokensFromReasoningEffort(
      "high",     // effort
      1024,       // Anthropic minimum
      2000,       // max completion tokens
    )
    // Returns: 1804
    ```
  </Tab>
</Tabs>

## Example 2: Estimate effort from tokens (Bedrock Nova)

<Tabs>
  <Tab title="JSON">
    **Input**:

    ```json theme={null}
    {
      "model": "bedrock/us.amazon.nova-pro-v1:0",
      "max_completion_tokens": 4096,
      "reasoning": {
        "max_tokens": 2000
      }
    }
    ```

    **Conversion Process**:

    1. `budgetTokens = 2000`
    2. `minBudgetTokens = 1` (Nova)
    3. `maxCompletionTokens = 4096`
    4. `ratio = (2000 - 1) / (4096 - 1)`
    5. `ratio = 1999 / 4095`
    6. `ratio = 0.488` (48.8%)
    7. Since `0.25 < 0.488 ≤ 0.60` → **Result: "medium"**

    **Bedrock Nova Request Generated**:

    ```json theme={null}
    {
      "reasoningConfig": {
        "type": "enabled",
        "maxReasoningEffort": "medium"
      }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    import (
      "github.com/maximhq/bifrost/core/providers/utils"
      "github.com/maximhq/bifrost/core/schemas"
    )

    // Using Bifrost Go SDK with max_tokens (not effort)
    chatReq := &schemas.BifrostChatRequest{
      Provider: schemas.Bedrock,
      Model:    "us.amazon.nova-pro-v1:0",
      Input:    messages,
      Params: &schemas.ChatParameters{
        MaxCompletionTokens: schemas.Ptr(4096),
        Reasoning: &schemas.ChatReasoning{
          MaxTokens: schemas.Ptr(2000), // Max tokens provided, effort not set
        },
      },
    }

    // Bifrost automatically estimates effort from max_tokens:
    // 1. Calculate ratio: (2000 - 1) / (4096 - 1) = 0.488
    // 2. Since 0.25 < 0.488 ≤ 0.60 → "medium"
    // 3. Send to Bedrock Nova with effort: "medium"

    // Alternatively, manually call the estimator function:
    effort := utils.GetReasoningEffortFromBudgetTokens(
      2000,  // budget tokens
      1,     // Nova minimum
      4096,  // max completion tokens
    )
    // Returns: "medium"
    ```
  </Tab>
</Tabs>
