---
title: "Anthropic: Dropped Parameters"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Anthropic: Dropped Parameters."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic-5.md
---

# Anthropic

> Source: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Anthropic: Dropped Parameters.

## Dropped Parameters

The following parameters are silently ignored: frequency_penalty, presence_penalty, logit_bias, logprobs, top_logprobs, seed, service_tier

## Extra Parameters

Use extra_params (SDK) or pass directly in request body (Gateway) for Anthropic-specific fields:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "anthropic/claude-3-5-sonnet",
>     "messages": [{"role": "user", "content": "Hello"}],
>     "top_k": 40
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Anthropic,
>     Model:    "claude-3-5-sonnet",
>     Input:    messages,
>     Params: &schemas.ChatParameters{
>         ExtraParams: map[string]interface{}{
>             "top_k": 40,
>         },
>     },
> })
> ```

Anthropic also accepts a top-level "cache_control": {"type": "ephemeral"} object on /anthropic/v1/messages requests to enable automatic prompt caching, and Bifrost now forwards that directive through unchanged.

## Auto-inject cache breakpoints

Agentic clients such as Codex send no cache markers, so nothing is cached and every
turn pays full price for a prompt that barely changed. Bifrost can add the marker for
them: set prompt_cache.auto_inject on the provider and the first cacheable block is
marked automatically.

Claude is the primary case, and everything on this page about cache_control applies
to injected markers too. See [Prompt caching](by-subject/bifrost/features/bifrost-features-prompt-caching.md) for the configuration,
the injection point syntax, and the per-request override.

## Cache Control

Cache directives can be added to system messages, user messages, and tool definitions to enable prompt caching:

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "anthropic/claude-3-5-sonnet",
>     "messages": [
>       {
>         "role": "user",
>         "content": [
>           {
>             "type": "text",
>             "text": "This is cached context",
>             "cache_control": {"type": "ephemeral"}
>           }
>         ]
>       }
>     ],
>     "system": [
>       {
>         "type": "text",
>         "text": "You are a helpful assistant",
>         "cache_control": {"type": "ephemeral"}
>       }
>     ]
>   }'
> ```

## Cache Control (cont. 1)

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Anthropic,
>     Model:    "claude-3-5-sonnet",
>     Input: []schemas.ChatMessage{
>         {
>             Role: schemas.ChatMessageRoleUser,
>             Content: &schemas.ChatMessageContent{
>                 ContentBlocks: []schemas.ChatContentBlock{
>                     {
>                         Text: schemas.Ptr("This is cached context"),
>                         CacheControl: &schemas.CacheControl{
>                             Type: schemas.Ptr("ephemeral"),
>                         },
>                     },
>                 },
>             },
>         },
>     },
>     SystemMessages: []schemas.ChatMessage{
>         {
>             Role: schemas.ChatMessageRoleSystem,
>             Content: &schemas.ChatMessageContent{
>                 ContentBlocks: []schemas.ChatContentBlock{
>                     {
>                         Text: schemas.Ptr("You are a helpful assistant"),
>                         CacheControl: &schemas.CacheControl{
>                             Type: schemas.Ptr("ephemeral"),
>                         },
>                     },
>                 },
>             },
>         },
>     },
> })
> ```
