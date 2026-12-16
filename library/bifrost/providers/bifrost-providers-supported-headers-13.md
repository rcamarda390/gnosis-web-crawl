---
title: "Request Options: Extra Headers (x-bf-eh-\\*)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Extra Headers (x-bf-eh-\\*)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-12.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-14.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Extra Headers (x-bf-eh-\*).

## Extra Headers (x-bf-eh-\*)

Context Key: BifrostContextKeyExtraHeaders\
Header Pattern: x-bf-eh-{header-name}\
Type: map[string][]string\
Required: No

Pass custom headers to providers. The x-bf-eh- prefix is stripped before forwarding.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-eh-user-id: user-123' \
> --header 'x-bf-eh-tracking-id: trace-456' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> extraHeaders := map[string][]string{
>     "user-id":     {"user-123"},
>     "tracking-id": {"trace-456"},
> }
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKeyExtraHeaders, extraHeaders)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

The headers x-bf-eh-user-id and x-bf-eh-tracking-id are forwarded to the provider as user-id and tracking-id respectively.

When the OTel plugin is enabled, each forwarded header is also attached to the llm.call span as a gen_ai.request.extra_header.<name> attribute, so the same metadata you send to the provider is searchable in your observability backend without extra wiring.

Example use cases:

* User identification: x-bf-eh-user-id, x-bf-eh-tenant-id
* Request tracking: x-bf-eh-correlation-id, x-bf-eh-trace-id
* Custom metadata: x-bf-eh-department, x-bf-eh-cost-center
* A/B testing: x-bf-eh-experiment-id, x-bf-eh-variant

Example: forwarding a session ID

Send a stable session-id for each user session so every LLM call shares the same value on both the provider request and the OTel span:

## Extra Headers (x-bf-eh-\*) (cont. 1)

```bash theme={null}
curl --location 'http://localhost:8080/v1/chat/completions' \
--header 'x-bf-eh-session-id: sess-abc-123' \
--header 'Content-Type: application/json' \
--data '{
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello!"}]
}'
```

Result:

* Provider receives session-id: sess-abc-123 in the request headers.
* OTel llm.call span gets attribute gen_ai.request.extra_header.session-id = "sess-abc-123" so you can filter or group traces by session in Grafana, Datadog, Honeycomb, Langfuse, etc.

## Log Metadata (x-bf-lh-\*)

Context Key: BifrostContextKeyRequestHeaders\
Header Pattern: x-bf-lh-{name}\
Type: map[string]string\
Required: No

Attach labels to the request's log entry. The x-bf-lh- prefix is stripped and the rest becomes the metadata key, so x-bf-lh-tenant: acme is stored as tenant = acme. Works for both LLM and MCP requests and needs no configuration.

Unlike x-bf-dim-*, these labels are not forwarded to other observability backends by default, and never become Prometheus labels, which makes them a good fit for high-cardinality values such as tenant or user IDs. The OTel and Maxim plugins only pick them up if their request_headers setting matches them (for example x-bf-lh-*), and then keep the full header name.

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-bf-lh-tenant: acme' \
> --header 'x-bf-lh-env: production' \
> --header 'Content-Type: application/json' \
> --data '{
>     "model": "openai/gpt-4o-mini",
>     "messages": [{"role": "user", "content": "Hello!"}]
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> // Set the labels as request headers, keeping the x-bf-lh- prefix
> headers := map[string]string{
>     "x-bf-lh-tenant": "acme",
>     "x-bf-lh-env":    "production",
> }
> ctx := context.Background()
> ctx = context.WithValue(ctx, schemas.BifrostContextKeyRequestHeaders, headers)
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.OpenAI,
>     Model:    "gpt-4o-mini",
>     Input:    messages,
> })
> ```
