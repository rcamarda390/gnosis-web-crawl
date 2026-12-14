---
title: "Reasoning: Example 2: Estimate effort from tokens (Bedrock Nova)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Example 2: Estimate effort from tokens (Bedrock Nova)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-9.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-11.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Example 2: Estimate effort from tokens (Bedrock Nova).

## Example 2: Estimate effort from tokens (Bedrock Nova)

> [tab] JSON
>
> Input:
>
> ```json theme={null}
> {
>   "model": "bedrock/us.amazon.nova-pro-v1:0",
>   "max_completion_tokens": 4096,
>   "reasoning": {
>     "max_tokens": 2000
>   }
> }
> ```
>
> Conversion Process:
>
> 1. budgetTokens = 2000
> 2. minBudgetTokens = 1 (Nova)
> 3. maxCompletionTokens = 4096
> 4. ratio = (2000 - 1) / (4096 - 1)
> 5. ratio = 1999 / 4095
> 6. ratio = 0.488 (48.8%)
> 7. Since 0.25 < 0.488 ≤ 0.60 → Result: "medium"
>
> Bedrock Nova Request Generated:
>
> ```json theme={null}
> {
>   "reasoningConfig": {
>     "type": "enabled",
>     "maxReasoningEffort": "medium"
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
> // Using Bifrost Go SDK with max_tokens (not effort)
> chatReq := &schemas.BifrostChatRequest{
>   Provider: schemas.Bedrock,
>   Model:    "us.amazon.nova-pro-v1:0",
>   Input:    messages,
>   Params: &schemas.ChatParameters{
>     MaxCompletionTokens: schemas.Ptr(4096),
>     Reasoning: &schemas.ChatReasoning{
>       MaxTokens: schemas.Ptr(2000), // Max tokens provided, effort not set
>     },
>   },
> }
>
> // Bifrost automatically estimates effort from max_tokens:
> // 1. Calculate ratio: (2000 - 1) / (4096 - 1) = 0.488
> // 2. Since 0.25 < 0.488 ≤ 0.60 → "medium"
> // 3. Send to Bedrock Nova with effort: "medium"
>
> // Alternatively, manually call the estimator function:
> effort := utils.GetReasoningEffortFromBudgetTokens(
>   2000,  // budget tokens
>   1,     // Nova minimum
>   4096,  // max completion tokens
> )
> // Returns: "medium"
> ```

## Example 3: Both fields provided (priority used)

> [tab] JSON
>
> Input:
>
> ```json theme={null}
> {
>   "model": "anthropic/claude-3-5-sonnet",
>   "max_completion_tokens": 4096,
>   "reasoning": {
>     "effort": "medium",
>     "max_tokens": 2500
>   }
> }
> ```
>
> Logic for Max-Tokens-Based Provider:
>
> 1. Check: Is max_tokens provided? → YES
> 2. Use max_tokens directly (ignore effort)
> 3. Validate: 2500 >= 1024? → YES
>
> Anthropic Request Generated:
>
> ```json theme={null}
> {
>   "thinking": {
>     "type": "enabled",
>     "budget_tokens": 2500
>   }
> }
> ```
>
> Note: The effort: "medium" is completely ignored because max_tokens takes priority.

> [tab] Go SDK
>
> ```go theme={null}
> import "github.com/maximhq/bifrost/core/schemas"
>
> // Using Bifrost Go SDK with BOTH effort and max_tokens
> chatReq := &schemas.BifrostChatRequest{
>   Provider: schemas.Anthropic,
>   Model:    "claude-3-5-sonnet-20241022",
>   Input:    messages,
>   Params: &schemas.ChatParameters{
>     MaxCompletionTokens: schemas.Ptr(4096),
>     Reasoning: &schemas.ChatReasoning{
>       Effort:    schemas.Ptr("medium"),   // Provided but ignored
>       MaxTokens: schemas.Ptr(2500),       // This takes priority
>     },
>   },
> }
>
> // Bifrost Priority Logic:
> // 1. For max-tokens-based providers (Anthropic):
> //    → Check if max_tokens is provided? YES
> //    → Use it directly: 2500
> //    → Ignore effort: "medium"
> //    → Validate: 2500 >= 1024? YES ✓
> // 2. Send to Anthropic with budget_tokens: 2500
>
> // Result: effort is completely ignored, max_tokens is used
> ```
