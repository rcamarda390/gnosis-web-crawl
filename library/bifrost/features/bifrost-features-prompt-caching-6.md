---
title: "Auto Prompt Caching: Per-request override"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Auto Prompt Caching: Per-request override."
relates_to:
  - by-subject/bifrost/features/bifrost-features-prompt-caching.md
  - by-subject/bifrost/features/bifrost-features-prompt-caching-5.md
  - by-subject/bifrost/features/bifrost-features-prompt-caching-7.md
---

# Auto Prompt Caching

> Source: https://docs.getbifrost.ai/features/prompt-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Auto Prompt Caching: Per-request override.

## Per-request override

The x-bf-prompt-cache-auto-inject header flips auto_inject for a single request.
Send true to inject on a request to a provider that has it off, or false to leave a
request alone when the provider has it on.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-prompt-cache-auto-inject: false' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "anthropic/claude-sonnet-4-5",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKeyPromptCacheAutoInject, false)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> 	Provider: schemas.Anthropic,
> 	Model:    "claude-sonnet-4-5",
> 	Input:    messages,
> })
> ```

Two limits apply to the override:

* It cannot manufacture opt-in. The header only takes effect on a provider that has a prompt_cache block configured. A provider with no block is one whose operator has expressed no opinion, and a request header must not spend a cache marker or change the billing profile on their behalf. Configure {"auto_inject": false} on the provider if you want callers to opt in per request.
* Only auto_inject is overridable. The TTL and injection points stay a config-level decision. A caller that wants specific placement can send the markers itself, and caller markers always win.

The model capability gate applies either way, so the header cannot force a marker onto a
model that has no use for one.

## Verifying that caching works

A 200 response alone does not mean the cache was used. Read the usage block.

On Chat Completions, Bifrost surfaces the provider's cache counters under
usage.prompt_tokens_details:

```json theme={null}
{
  "usage": {
    "prompt_tokens": 4213,
    "completion_tokens": 88,
    "prompt_tokens_details": {
      "cached_read_tokens": 4096,
      "cached_write_tokens": 0
    }
  }
}
```

On the Responses API the same counters appear under usage.input_tokens_details.

On OpenAI's gpt-5.6 family and later, the Responses API also splits writes by
lifetime. Bifrost records the split under cached_write_token_details and passes OpenAI's
cache_write_tokens_details back whenever either bucket is non-zero:

```json theme={null}
{
  "usage": {
    "input_tokens_details": {
      "cached_tokens": 4000,
      "cache_write_tokens": 7000,
      "cache_write_tokens_details": { "ttl_30m_tokens": 3000, "ttl_12h_tokens": 4000 },
      "cached_write_token_details": {
        "cached_write_tokens_5m": 0, "cached_write_tokens_1h": 0,
        "cached_write_tokens_30m": 3000, "cached_write_tokens_12h": 4000
      }
    }
  }
}
```

Expect the first request in a session to report cached_write_tokens and the following
requests to report cached_read_tokens. If every turn reports writes and no reads, the
cached prefix is changing between turns: check for a timestamp in the system prompt,
tools listed in a different order, or a client that rewrites earlier messages.

To see exactly where the marker landed, send x-bf-send-back-raw-request: true and
inspect extra_fields.raw_request. See
[Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md).
