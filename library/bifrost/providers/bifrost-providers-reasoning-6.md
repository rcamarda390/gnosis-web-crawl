---
title: "Reasoning: Gemini (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/reasoning.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Reasoning: Gemini (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-reasoning.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-5.md
  - by-subject/bifrost/providers/bifrost-providers-reasoning-7.md
---

# Reasoning

> Source: https://docs.getbifrost.ai/providers/reasoning.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Reasoning: Gemini (cont. 2).

## Gemini (cont. 2)

> [tab] Disable Reasoning (JSON)
>
> ```json theme={null}
> // Bifrost Request - Method 1
> {
>   "reasoning": {
>     "max_tokens": 0
>   }
> }
>
> // Bifrost Request - Method 2
> {
>   "reasoning": {
>     "effort": "none"
>   }
> }
>
> // Gemini Request - Both become
> {
>   "generation_config": {
>     "thinking_config": {
>       "include_thoughts": false,
>       "thinking_budget": 0
>     }
>   }
> }
> ```

> [tab] Go SDK Examples
>
> ```go theme={null}
> // Using Bifrost Go SDK with Gemini
> // Example 1: Dynamic budget
> chatReq := &schemas.BifrostChatRequest{
>   Provider: schemas.Gemini,
>   Model:    "gemini-2.0-flash-thinking-exp-1219",
>   Input:    messages,
>   Params: &schemas.ChatParameters{
>     MaxCompletionTokens: schemas.Ptr(4096),
>     Reasoning: &schemas.ChatReasoning{
>       MaxTokens: schemas.Ptr(-1), // Let Gemini decide
>     },
>   },
> }
>
> // Example 2: Effort-based for Gemini 3.0+
> chatReq := &schemas.BifrostChatRequest{
>   Provider: schemas.Gemini,
>   Model:    "gemini-3.0-flash",
>   Input:    messages,
>   Params: &schemas.ChatParameters{
>     MaxCompletionTokens: schemas.Ptr(4096),
>     Reasoning: &schemas.ChatReasoning{
>       Effort: schemas.Ptr("high"), // Converts to thinkingLevel
>     },
>   },
> }
>
> // Example 3: Budget-based (all versions)
> chatReq := &schemas.BifrostChatRequest{
>   Provider: schemas.Gemini,
>   Model:    "gemini-2.5-flash",
>   Input:    messages,
>   Params: &schemas.ChatParameters{
>     MaxCompletionTokens: schemas.Ptr(4096),
>     Reasoning: &schemas.ChatReasoning{
>       MaxTokens: schemas.Ptr(3000), // Direct budget
>     },
>   },
> }
> ```

#### Response Conversion

## Gemini (cont. 3)

> [tab] Response (JSON)
>
> ```json theme={null}
> // Gemini Response
> {
>   "candidates": [{
>     "content": {
>       "parts": [
>         {
>           "thought": true,
>           "text": "Analyzing the problem..."
>         },
>         {
>           "text": "The answer is 42."
>         }
>       ]
>     }
>   }]
> }
>
> // Bifrost Response
> {
>   "choices": [{
>     "message": {
>       "content": "The answer is 42.",
>       "reasoning": "Analyzing the problem...",
>       "reasoning_details": [{
>         "index": 0,
>         "type": "text",
>         "text": "Analyzing the problem..."
>       }]
>     }
>   }]
> }
> ```

> [tab] Response (Go)
>
> ```go theme={null}
> // After calling Bifrost Chat Completions with Gemini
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
> fmt.Printf("Reasoning: %s\n", message.Reasoning)
>
> // Access detailed reasoning blocks
> for i, details := range message.ReasoningDetails {
>   if details.Type == "text" {
>     fmt.Printf("Thinking block %d:\n%s\n", i, details.Text)
>   }
> }
>
> // Access final answer
> fmt.Printf("Answer:\n%s\n", message.Content)
> ```

#### Conversion Summary

Bifrost → Gemini (Request):
