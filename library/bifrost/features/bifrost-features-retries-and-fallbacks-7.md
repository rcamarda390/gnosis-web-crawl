---
title: "Retries & Fallbacks: How fallbacks work"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks: How fallbacks work."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-6.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-8.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks: How fallbacks work.

## How fallbacks work

1. Primary attempt: Tries your configured provider with its full retry budget
2. Fallback decision: If the primary fails, Bifrost moves to the first fallback, whatever the error. It does not when the caller cancelled the request, when a plugin set AllowFallbacks = false on the error, or when the error is the request's own fault (caller_fault, see how failures are classified) and the fallbacks were added by the model catalog for a bare model rather than named by the caller or a routing rule
3. Sequential fallbacks: Each fallback provider also gets its own full retry budget
4. First success wins: Returns the response from the first provider that succeeds
5. All fail: Returns the original error from the primary provider, with the primary's provider response headers (its request ID and rate-limit headers), not the last fallback's. A fallback whose provider is not configured, or that cannot serve the request type, is skipped. A fallback the caller cancels stops the chain and its error is returned. Exception: if a plugin on a fallback provider sets AllowFallbacks = false on the error (e.g. a security or compliance plugin that should halt the chain regardless of remaining fallbacks), Bifrost stops immediately and returns that fallback's error rather than continuing to the next provider or returning the primary error.

Each fallback runs the per-attempt plugins again (semantic caching, governance checks, logging); routing does not run again. See Plugin execution for what a fallback keeps and what it drops.

## Implementation

> [tab] Gateway
>
> Pass a fallbacks array in the request body. Each entry specifies a provider/model string:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [
>       {
>         "role": "user",
>         "content": "Explain quantum computing in simple terms"
>       }
>     ],
>     "fallbacks": [
>       "anthropic/claude-3-5-sonnet-20241022",
>       "bedrock/anthropic.claude-3-sonnet-20240229-v1:0"
>     ],
>     "max_tokens": 1000,
>     "temperature": 0.7
>   }'
> ```
>
> The response's extra_fields.routing_info tells you which provider actually served the request, and whether it was a fallback. On the drop-in SDK routes, whose responses have no extra_fields, read the same facts from the [response headers](by-subject/bifrost/providers/bifrost-providers-response-headers.md):
>
> ```json theme={null}
> {
>   "id": "chatcmpl-123",
>   "object": "chat.completion",
>   "choices": [
>     {
>       "index": 0,
>       "message": {
>         "role": "assistant",
>         "content": "Quantum computing is like having a super-powered calculator..."
>       },
>       "finish_reason": "stop"
>     }
>   ],
>   "usage": {
>     "prompt_tokens": 12,
>     "completion_tokens": 150,
>     "total_tokens": 162
>   },
>   "extra_fields": {
>     "routing_info": {
>       "provider": "anthropic",
>       "model": "claude-3-5-sonnet-20241022",
>       "is_fallback": true,
>       "primary_provider": "openai",
>       "primary_model": "gpt-4o-mini"
>     },
>     "latency": 1.2
>   }
> }
> ```
