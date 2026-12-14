---
title: "Semantic Caching: Triggering the cache (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/semantic-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Semantic Caching: Triggering the cache (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-semantic-caching.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-6.md
  - by-subject/bifrost/features/bifrost-features-semantic-caching-8.md
---

# Semantic Caching

> Source: https://docs.getbifrost.ai/features/semantic-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Semantic Caching: Triggering the cache (cont. 1).

## Triggering the cache (cont. 1)

> [!NOTE]
>
> By default every cache entry is scoped to the identity that wrote it, on top of whatever
> x-bf-cache-key/default_cache_key you set. The identity is the request's resolved virtual key
> and, where the request is attributed to a user, that user. Two different identities never share
> a cache entry, even with the exact same cache key and prompt. Requests that carry no identity
> share entries only with each other. Set disable_identity_scoping: true (or turn off Scope
> Cache by Identity in the UI) to let every identity share entries by cache key; entries written
> in one mode are not served in the other.
>
> The identity is folded into the entry's hash and is never stored on the entry, so the stored
> cache key stays the value you sent. Clearing a key with
> DELETE /api/cache/clear-by-key/{cacheKey} removes every identity's entries under that key.

> [!NOTE]
>
> Responses that carry tool calls (chat tool_calls, or Responses API function_call,
> custom_tool_call, computer_call, local_shell_call, mcp_call, mcp_approval_request items)
> are not cached by default: a replayed tool call would run in a later caller's agent loop with arguments the model
> chose for someone else's prompt. Set cache_tool_call_responses: true to opt in.

> [!NOTE]
>
> When a request carries a resolved virtual key, the effective cache partition is automatically
> scoped to that virtual key on top of whatever x-bf-cache-key/default_cache_key you set - two
> different virtual keys can never share a cache entry, even if they're configured with the exact
> same cache key. This applies with zero configuration; there's nothing to opt into. Requests
> without a virtual key (no governance/VK enforcement in use) are partitioned by cache key alone,
> same as before.

## Triggering the cache (cont. 2)

> [tab] HTTP API
>
> Set the cache key in the x-bf-cache-key header:
>
> ```bash theme={null}
> # This request WILL be cached
> curl -H "x-bf-cache-key: session-123" ...
>
> # This request will NOT be cached (no header, no default_cache_key)
> curl ...
> ```

> [tab] Go SDK
>
> Set the cache key in the request context:
>
> ```go theme={null}
> // This request WILL be cached
> ctx = context.WithValue(ctx, semanticcache.CacheKey, "session-123")
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), request)
>
> // This request will NOT be cached (no context value)
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), request)
> ```
