---
title: "Request Options: Log Metadata (x-bf-lh-\\*) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Log Metadata (x-bf-lh-\\*) (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-13.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-15.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Log Metadata (x-bf-lh-\*) (cont. 1).

## Log Metadata (x-bf-lh-\*) (cont. 1)

These labels are merged with [configured logging headers](by-subject/bifrost/features/bifrost-features-observability-default.md) and x-bf-dim-* dimensions into the same metadata, and you can filter logs by them. If an x-bf-lh-* label and an x-bf-dim-* dimension use the same key, the x-bf-lh-* value wins. If a [virtual key](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) defines metadata with the same key, the virtual key's value wins, so callers cannot override attribution set on the key.

> [!NOTE]
>
> Avoid sending secrets in x-bf-lh-* headers, since the values are stored in logs.

## Semantic Cache Options

These options control semantic caching behavior.

## Cache Key

Context Key: semanticcache.CacheKey
Header: x-bf-cache-key
Type: string
Required: No

Specify a custom cache key for semantic cache lookups.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-cache-key: custom-key-123' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, semanticcache.CacheKey, "custom-key-123")
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Cache TTL

Context Key: semanticcache.CacheTTLKey
Header: x-bf-cache-ttl
Type: time.Duration (header value: duration string like "30s" or "5m", or seconds as integer)
Required: No

Set a custom time-to-live for cached responses.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-cache-ttl: 300' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, semanticcache.CacheTTLKey, 5*time.Minute)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

Accepts duration strings ("30s", "5m", "1h") or plain numbers (treated as seconds).

## Cache Threshold

Context Key: semanticcache.CacheThresholdKey
Header: x-bf-cache-threshold
Type: float64 (range: 0.0 to 1.0)
Required: No

Set the similarity threshold for semantic cache matching.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-cache-threshold: 0.85' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> ctx := context.Background()
> ctx = context.WithValue(ctx, semanticcache.CacheThresholdKey, 0.85)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```
