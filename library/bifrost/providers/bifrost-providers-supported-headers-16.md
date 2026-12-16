---
title: "Request Options: Maxim Trace ID"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Maxim Trace ID."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-15.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-17.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Maxim Trace ID.

## Maxim Trace ID

Context Key: maxim.TraceIDKey
Header: x-bf-maxim-trace-id
Type: string
Required: No

Set the Maxim trace ID for distributed tracing.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-maxim-trace-id: trace-12345' \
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
> ctx = context.WithValue(ctx, maxim.TraceIDKey, "trace-12345")
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Maxim Generation ID

Context Key: maxim.GenerationIDKey
Header: x-bf-maxim-generation-id
Type: string
Required: No

Set the Maxim generation ID for request correlation.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-maxim-generation-id: gen-12345' \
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
> ctx = context.WithValue(ctx, maxim.GenerationIDKey, "gen-12345")
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

## Unified dimensions (x-bf-dim-\*)

Context Key: BifrostContextKeyDimensions\
Header Pattern: x-bf-dim-{name}\
Type: map[string]string\
Required: No

Add per-request dimensions once and have Bifrost forward them to all observability backends:

* internal logs as request metadata
* OpenTelemetry span attributes
* Prometheus custom labels when the dimension name matches a configured label
* Maxim generation and trace tags

x-bf-dim-* is now the canonical header prefix for runtime observability metadata.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-dim-environment: production' \
> --header 'x-bf-dim-team: engineering' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> dims := map[string]string{
>     "environment": "production",
>     "team":        "engineering",
> }
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKeyDimensions, dims)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.OpenAI,
>     Model:    "gpt-4o-mini",
>     Input:    messages,
> })
> ```

> [!NOTE]
>
> x-bf-dim-* values cannot override reserved Bifrost context keys such as request IDs or virtual keys. Also avoid sending secrets or PII in dimensions because they are propagated to observability backends.
> For x-bf-dim-*, reserved metric labels path and method are ignored at runtime.
