---
title: "Reasoning: Provider-Specific Constants"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Provider-Specific Constants."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-8.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-10.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Provider-Specific Constants.

## Provider-Specific Constants

Different providers have different constraints on reasoning budget:

### Min Budget Constants

| Provider | File | MinBudgetTokens | Reason |
| - | - | - | - |
| Anthropic | core/providers/anthropic/types.go | 1024 | Anthropic API requirement |
| Bedrock Anthropic | core/providers/bedrock/types.go | 1024 | Same as Anthropic |
| Bedrock Nova | core/providers/bedrock/types.go | 1 | More flexible |
| Cohere | core/providers/cohere/types.go | 1 | Flexible |
| Gemini | core/providers/gemini/types.go | 1024 | Default minimum for conversions |

### Default Completion Tokens (for ratio calculation)

When max_completion_tokens is not provided, these defaults are used for ratio calculations:

| Provider | Default | File |
| - | - | - |
| OpenAI, Anthropic, Cohere, Bedrock | 4096 | core/providers/*/types.go |
| Gemini | 8192 | core/providers/gemini/types.go |

## Example 1: Estimate tokens from effort (Anthropic)

> [tab] JSON
>
> Input:
>
> ```json theme={null}
> {
>   "model": "anthropic/claude-3-5-sonnet",
>   "max_completion_tokens": 2000,
>   "reasoning": {
>     "effort": "high"
>   }
> }
> ```
>
> Conversion Process:
>
> 1. effort = "high" → ratio = 0.80
> 2. minBudgetTokens = 1024 (Anthropic)
> 3. maxCompletionTokens = 2000
> 4. budget = 1024 + (0.80 × (2000 - 1024))
> 5. budget = 1024 + (0.80 × 976)
> 6. budget = 1024 + 780
> 7. Result: 1804 tokens
>
> Anthropic Request Generated:
>
> ```json theme={null}
> {
>   "thinking": {
>     "type": "enabled",
>     "budget_tokens": 1804
>   }
> }
> ```

> [tab] Go SDK
>
> ```go theme={null}
> import (
>   "github.com/maximhq/bifrost/core/providers/utils"
>   "github.com/maximhq/bifrost/core/schemas"
> )
>
> // Using Bifrost Go SDK
> chatReq := &schemas.BifrostChatRequest{
>   Provider: schemas.Anthropic,
>   Model:    "claude-3-5-sonnet-20241022",
>   Input:    messages,
>   Params: &schemas.ChatParameters{
>     MaxCompletionTokens: schemas.Ptr(2000),
>     Reasoning: &schemas.ChatReasoning{
>       Effort: schemas.Ptr("high"), // Effort provided, max_tokens not set
>     },
>   },
> }
>
> // Bifrost automatically converts effort to budget tokens:
> // 1. Get ratio for "high": 0.80
> // 2. Calculate: 1024 + (0.80 × (2000 - 1024)) = 1804
> // 3. Send to Anthropic with budget_tokens: 1804
>
> // Alternatively, manually call the estimator function:
> budgetTokens, _ := utils.GetBudgetTokensFromReasoningEffort(
>   "high",     // effort
>   1024,       // Anthropic minimum
>   2000,       // max completion tokens
> )
> // Returns: 1804
> ```
