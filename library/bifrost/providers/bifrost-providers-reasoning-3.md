---
title: "Reasoning: Anthropic"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Anthropic."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-2.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-4.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Anthropic.

## Anthropic

Anthropic uses a thinking parameter with different structure.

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
> // Anthropic Request
> {
>   "thinking": {
>     "type": "enabled",
>     "budget_tokens": 4096
>   }
> }
> ```

> [tab] Request Conversion (Go)
>
> ```go theme={null}
> // Using Bifrost Go SDK
> chatReq := &schemas.BifrostChatRequest{
>   Provider: schemas.Anthropic,
>   Model:    "claude-3-5-sonnet-20241022",
>   Input:    messages,
>   Params: &schemas.ChatParameters{
>     MaxCompletionTokens: schemas.Ptr(4096),
>     Reasoning: &schemas.ChatReasoning{
>       MaxTokens: schemas.Ptr(4096), // Anthropic native field
>     },
>   },
> }
>
> // Bifrost converts to Anthropic format:
> // {
> //   "thinking": {
> //     "type": "enabled",
> //     "budget_tokens": 4096
> //   }
> // }
> ```

> [tab] Response Conversion (JSON)
>
> ```json theme={null}
> // Anthropic Response (content blocks)
> {
>   "content": [
>     {
>       "type": "thinking",
>       "thinking": "Let me analyze this step by step...",
>       "signature": "EqoBCkgIAR..."
>     },
>     {
>       "type": "text",
>       "text": "The answer is 42."
>     }
>   ]
> }
>
> // Bifrost Response
> {
>   "choices": [{
>     "message": {
>       "content": "The answer is 42.",
>       "reasoning": "Let me analyze this step by step...",
>       "reasoning_details": [{
>         "index": 0,
>         "type": "text",
>         "text": "Let me analyze this step by step...",
>         "signature": "EqoBCkgIAR..."
>       }]
>     }
>   }]
> }
> ```

## Anthropic (cont. 1)

> [tab] Response Conversion (Go)
>
> ```go theme={null}
> // After calling Bifrost Chat Completions with reasoning
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), chatReq)
> if err != nil {
>   log.Fatal(err)
> }
>
> // Extract reasoning from response
> choice := resp.Choices[0]
> message := choice.Message
>
> // Access combined reasoning text
> reasoningText := message.Reasoning
>
> // Access detailed reasoning blocks
> for i, details := range message.ReasoningDetails {
>   fmt.Printf("Block %d: %s\n", i, details.Text)
>   if details.Signature != "" {
>     fmt.Printf("  Signature: %s\n", details.Signature)
>   }
> }
> ```

Conversion Rules:

| Bifrost | Anthropic | Notes |
| - | - | - |
| reasoning.effort | thinking.type | Always mapped to "enabled" |
| reasoning.max_tokens | thinking.budget_tokens | Token budget for reasoning |
| reasoning.block_binding | thinking.block_binding | Adaptive or enabled thinking only; adds the thinking-binding-controls-2026-08-01 beta. On Bedrock Converse it goes in additionalModelRequestFields.thinking with anthropic_beta |

> [!WARNING]
>
> Critical Constraint: Anthropic requires reasoning.max_tokens >= 1024. Requests with lower values will fail with an error.

Dynamic Budget Handling:

| Input Value | Converted To |
| - | - |
| -1 (dynamic) | 1024 (minimum default) |
| < 1024 | Error |
| >= 1024 | Pass-through |

Code Reference: core/providers/anthropic/chat.go:104-134
