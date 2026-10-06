---
title: "Auto Prompt Caching: Per-request override"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-caching.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Auto Prompt Caching: Per-request override."
relates_to: ["bifrost-features-prompt-caching", "bifrost-features-prompt-caching-5", "bifrost-features-prompt-caching-7"]
---

# Auto Prompt Caching

> Source: https://docs.getbifrost.ai/features/prompt-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Auto Prompt Caching: Per-request override.

## Per-request override

The `x-bf-prompt-cache-auto-inject` header flips `auto_inject` for a single request.
Send `true` to inject on a request to a provider that has it off, or `false` to leave a
request alone when the provider has it on.

<Tabs>
  <Tab title="Gateway (cURL)">
    ```bash theme={null}
    curl --location 'http://localhost:8080/v1/chat/completions' \
    --header 'x-bf-prompt-cache-auto-inject: false' \
    --header 'Content-Type: application/json' \
    --data '{
        "model": "anthropic/claude-sonnet-4-5",
        "messages": [{"role": "user", "content": "Hello!"}]
    }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    ctx := context.Background()
    ctx = context.WithValue(ctx, schemas.BifrostContextKeyPromptCacheAutoInject, false)

    response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
    	Provider: schemas.Anthropic,
    	Model:    "claude-sonnet-4-5",
    	Input:    messages,
    })
    ```
  </Tab>
</Tabs>

Two limits apply to the override:

* **It cannot manufacture opt-in.** The header only takes effect on a provider that has a `prompt_cache` block configured. A provider with no block is one whose operator has expressed no opinion, and a request header must not spend a cache marker or change the billing profile on their behalf. Configure `{"auto_inject": false}` on the provider if you want callers to opt in per request.
* **Only `auto_inject` is overridable.** The TTL and injection points stay a config-level decision. A caller that wants specific placement can send the markers itself, and caller markers always win.

The model capability gate applies either way, so the header cannot force a marker onto a
model that has no use for one.

***

## Verifying that caching works

A `200` response alone does not mean the cache was used. Read the usage block.

On Chat Completions, Bifrost surfaces the provider's cache counters under
`usage.prompt_tokens_details`:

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

On the Responses API the same counters appear under `usage.input_tokens_details`.

Expect the first request in a session to report `cached_write_tokens` and the following
requests to report `cached_read_tokens`. If every turn reports writes and no reads, the
cached prefix is changing between turns: check for a timestamp in the system prompt,
tools listed in a different order, or a client that rewrites earlier messages.

To see exactly where the marker landed, send `x-bf-send-back-raw-request: true` and
inspect `extra_fields.raw_request`. See
[Request Options](/providers/request-options#send-back-raw-request).

***

## Cost considerations

Prompt caching is cheaper only when the cached prefix is read more often than it is
written. Cache reads are billed well below the fresh-input rate, but the turn that
writes the cache costs more than fresh input: on Anthropic, 1.25x for the default 5
minute TTL and 2x for the 1 hour TTL.

* **Agent loops** replay the same prefix every turn, often dozens of times within a minute. This is the case the feature is built for and the savings are large.
* **One-shot requests** never read what they wrote. Injecting a marker there costs 25% to 100% more on the marked prefix for nothing in return. Leave `auto_inject` off on providers that only serve one-shot traffic, or use the header to opt those requests out.
* **A 1 hour TTL** survives long pauses between turns but doubles the write cost. Use it when turns are minutes apart, such as a human-in-the-loop workflow, and stay on the default when turns are seconds apart.

***
