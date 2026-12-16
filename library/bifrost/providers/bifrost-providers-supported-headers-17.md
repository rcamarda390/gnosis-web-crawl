---
title: "Request Options: Maxim Tags (x-bf-maxim-\\*)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Maxim Tags (x-bf-maxim-\\*)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-16.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-18.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Maxim Tags (x-bf-maxim-\*).

## Maxim Tags (x-bf-maxim-\*)

Context Key: maxim.TagsKey
Header Pattern: x-bf-maxim-{tag-name}
Type: map[string]string
Required: No

Add Maxim-specific tags to traces. Any header starting with x-bf-maxim- that isn't a reserved header becomes a tag.

Use x-bf-dim-* for tags that should also appear in logs, OpenTelemetry, and Prometheus. Use x-bf-maxim-* only for Maxim-specific tagging or when you need to override a same-named dimension for Maxim.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-maxim-environment: production' \
> --header 'x-bf-maxim-team: engineering' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> tags := map[string]string{
>     "environment": "production",
>     "team":        "engineering",
> }
> ctx := context.Background()
> ctx = context.WithValue(ctx, maxim.TagsKey, tags)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Prometheus Options

Context Key: BifrostContextKey(labelName)
Header Pattern: x-bf-prom-{label-name}
Type: string
Required: No

Add custom labels to Prometheus metrics. The x-bf-prom- prefix is stripped and the remainder becomes the label name.

This header family is deprecated. Prefer x-bf-dim-*, which feeds Prometheus and the other observability backends together. If both x-bf-dim-foo and x-bf-prom-foo are present, the x-bf-dim-* value takes precedence for Prometheus.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-prom-environment: production' \
> --header 'x-bf-prom-team: engineering' \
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
> ctx = context.WithValue(ctx, schemas.BifrostContextKey("environment"), "production")
> ctx = context.WithValue(ctx, schemas.BifrostContextKey("team"), "engineering")
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Security Denylist

Bifrost maintains a security denylist of headers that are never forwarded to providers, regardless of configuration:

* proxy-authorization
* cookie
* host
* content-length
* connection
* transfer-encoding
* x-api-key (when used via x-bf-eh-*)
* x-goog-api-key (when used via x-bf-eh-*)
* x-bf-api-key (when used via x-bf-eh-*)
* x-bf-vk (when used via x-bf-eh-*)
* x-bf-direct-key (when used via x-bf-eh-*)

## Internal Context Keys

> [!WARNING]
>
> These context keys are read-only and set when request is completed. Do not set these values.

The following context keys are set by Bifrost internally.

* BifrostContextKeySelectedKeyID - The selected provider key ID.
* BifrostContextKeySelectedKeyName - The selected provider key name.
* BifrostContextKeyNumberOfRetries - Number of retry attempts made.
* BifrostContextKeyFallbackIndex - Index of fallback provider used.
* BifrostContextKeyFallbackRequestID - Request ID for fallback attempts.
* BifrostContextKeyStreamEndIndicator - Indicates if stream completed.
* BifrostContextKeyIntegrationType - Format type of integration used.
* BifrostContextKeyUserAgent - User agent from request.
