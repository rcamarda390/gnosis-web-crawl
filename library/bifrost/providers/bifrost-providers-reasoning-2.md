---
title: "Reasoning: Parameter Reference"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Parameter Reference."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-3.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Parameter Reference.

## Parameter Reference

#### Chat Completions API Parameters

| Parameter | Type | Description |
| - | - | - |
| effort | string | Reasoning intensity level |
| max_tokens | int | Maximum tokens for reasoning (budget) |
| block_binding | object | Claude only. {"prefix_mismatch_behavior": ...} with error or drop_block: what to do with a thinking block bound to a different conversation. Sent as thinking.block_binding with its beta when thinking is on; other providers ignore it |

#### Responses API Parameters

| Parameter | Type | Description |
| - | - | - |
| effort | string | Reasoning intensity level |
| max_tokens | int | Maximum tokens for reasoning (budget) |
| summary | string | Summary level: brief, detailed, or json |
| block_binding | object | Claude only. {"prefix_mismatch_behavior": ...} with error or drop_block: what to do with a thinking block bound to a different conversation. Sent as thinking.block_binding with its beta when thinking is on; other providers ignore it |

> [!NOTE]
>
> Responses API accepts the same effort and max_tokens parameters as Chat Completions, but adds an optional summary parameter for reasoning output summarization.

## OpenAI

OpenAI uses effort-based reasoning only. Bifrost applies priority logic:

1. If reasoning.effort is provided → use it directly
2. Else if reasoning.max_tokens is provided → estimate effort from it
3. The max_tokens field is cleared before sending to OpenAI

Conversion Examples:

> [tab] Effort (JSON)
>
> ```json theme={null}
> // Bifrost Request (with effort)
> {
>   "reasoning": {
>     "effort": "high"
>   }
> }
>
> // OpenAI Request Sent
> {
>   "reasoning": {
>     "effort": "high"
>   }
> }
> ```

> [tab] Effort (Go)
>
> ```go theme={null}
> // Bifrost request with effort (native field)
> chatReq := &schemas.BifrostChatRequest{
> 	Provider: schemas.OpenAI,
> 	Model:    "gpt-4o",
> 	Input:    messages,
> 	Params: &schemas.ChatParameters{
> 		MaxCompletionTokens: schemas.Ptr(4096),
> 		Reasoning: &schemas.ChatReasoning{
> 			Effort: schemas.Ptr("high"),
> 		},
> 	},
> }
>
> // OpenAI receives effort directly, max_tokens is cleared
> ```

> [tab] Max Tokens (JSON)
>
> ```json theme={null}
> // Bifrost Request (with max_tokens only)
> {
>   "max_completion_tokens": 4096,
>   "reasoning": {
>     "max_tokens": 3000
>   }
> }
>
> // Estimation: ratio = 3000/4096 ≈ 0.73 → "high"
> // OpenAI Request Sent
> {
>   "reasoning": {
>     "effort": "high"
>   }
> }
> ```

> [tab] Max Tokens (Go)
>
> ```go theme={null}
> // Bifrost request with max_tokens only
> chatReq := &schemas.BifrostChatRequest{
> 	Provider: schemas.OpenAI,
> 	Model:    "gpt-4o",
> 	Input:    messages,
> 	Params: &schemas.ChatParameters{
> 		MaxCompletionTokens: schemas.Ptr(4096),
> 		Reasoning: &schemas.ChatReasoning{
> 			MaxTokens: schemas.Ptr(3000),
> 		},
> 	},
> }
>
> // Bifrost estimates effort from max_tokens
> // ratio = 3000/4096 ≈ 0.73 → effort = "high"
> // OpenAI receives effort, max_tokens cleared
> ```

Supported Effort Levels: minimal, low, medium, high

> [!NOTE]
>
> When minimal is encountered, it's converted to low for non-OpenAI providers. OpenAI receives only: low, medium, high.
