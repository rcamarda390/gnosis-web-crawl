---
title: "Reasoning: Bedrock (Anthropic Models)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Bedrock (Anthropic Models)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-3.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-5.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Bedrock (Anthropic Models).

## Bedrock (Anthropic Models)

Bedrock uses the same structure as Anthropic for Claude models.

> [tab] Request (JSON)
>
> ```json theme={null}
> // Bifrost Request
> {
>   "reasoning": {
>     "effort": "high",
>     "max_tokens": 4096
>   }
> }
>
> // Bedrock Request (for Anthropic/Claude models)
> {
>   "additionalModelRequestFields": {
>     "reasoning_config": {
>       "type": "enabled",
>       "budget_tokens": 4096
>     }
>   }
> }
> ```

> [tab] Request (Go)
>
> ```go theme={null}
> // Using Bifrost Go SDK with Bedrock provider
> chatReq := &schemas.BifrostChatRequest{
>   Provider: schemas.Bedrock,
>   Model:    "us.anthropic.claude-3-5-sonnet-20241022-v2:0",
>   Input:    messages,
>   Params: &schemas.ChatParameters{
>     MaxCompletionTokens: schemas.Ptr(4096),
>     Reasoning: &schemas.ChatReasoning{
>       MaxTokens: schemas.Ptr(4096), // Bedrock Anthropic native field
>     },
>   },
> }
>
> // Bifrost converts to Bedrock format with reasoning_config
> ```

> [!NOTE]
>
> The same 1024 minimum token budget constraint applies to Bedrock Anthropic models. Attempts to set max_tokens below 1024 will result in an error.

Code Reference: core/providers/bedrock/utils.go:34-47

## Bedrock (Nova Models)

Bedrock Nova models use an effort-based approach similar to OpenAI.

> [tab] Request Conversion (JSON)
>
> ```json theme={null}
> // Bifrost Request
> {
>   "reasoning": {
>     "effort": "high",
>     "max_tokens": 4096
>   }
> }
>
> // Bedrock Request (for Nova models)
> {
>   "additionalModelRequestFields": {
>     "reasoningConfig": {
>       "type": "enabled",
>       "maxReasoningEffort": "high"
>     }
>   }
> }
> ```

> [tab] Request Conversion (Go)
>
> ```go theme={null}
> // Using Bifrost Go SDK with Bedrock Nova
> chatReq := &schemas.BifrostChatRequest{
>   Provider: schemas.Bedrock,
>   Model:    "us.amazon.nova-pro-v1:0",
>   Input:    messages,
>   Params: &schemas.ChatParameters{
>     MaxCompletionTokens: schemas.Ptr(4096),
>     Reasoning: &schemas.ChatReasoning{
>       Effort: schemas.Ptr("high"), // Nova native field
>     },
>   },
> }
>
> // Bifrost converts to Bedrock Nova format:
> // reasoningConfig: {
> //   type: "enabled",
> //   maxReasoningEffort: "high"
> // }
> ```

> [tab] Effort Levels
>
> | Bifrost Effort | Nova Effort | Configuration |
> | - | - | - |
> | minimal, low | "low" | Normal parameters allowed |
> | medium | "medium" | Normal parameters allowed |
> | high | "high" | Clears maxTokens, temperature, topP |

Key Differences from Anthropic:

* No minimum token budget constraint
* Uses effort levels instead of token budgets
* High effort mode automatically clears conflicting parameters

Code Reference: core/providers/bedrock/utils.go:48-89
