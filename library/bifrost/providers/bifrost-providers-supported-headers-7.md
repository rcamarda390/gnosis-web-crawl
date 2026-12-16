---
title: "Request Options: Request ID"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-headers.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Request Options: Request ID."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-headers.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-6.md
  - by-subject/bifrost/providers/bifrost-providers-supported-headers-8.md
---

# Request Options

> Source: https://docs.getbifrost.ai/providers/supported-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Request Options: Request ID.

## Request ID

Context Key: BifrostContextKeyRequestID
Header: x-request-id
Type: string
Required: No

Set a custom request ID for tracking and correlation. If not provided, Bifrost generates a UUID. Either way, the gateway returns it in the x-bifrost-request-id response header (see Correlation response headers).

> [tab] Gateway (cURL)
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/v1/chat/completions' \
> --header 'x-request-id: req-12345-abc' \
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
> ctx = context.WithValue(ctx, schemas.BifrostContextKeyRequestID, "req-12345-abc")
>
> response, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
> Provider: schemas.OpenAI,
> Model: "gpt-4o-mini",
> Input: messages,
> })
>
> ```

#### Correlation response headers

Every traced gateway request echoes the correlation IDs so you can pivot from a single request into its logs and trace in tools like Grafana (Loki + Tempo):

| Response header | Description |
| - | - |
| x-bifrost-request-id | The request ID you sent, or the UUID Bifrost generated when none was provided. It is also the ID of the request's log entry (GET /api/logs/{id}). |
| x-bifrost-trace-id | The trace ID linking all spans for the request. Inherited from an incoming W3C traceparent when present, otherwise generated. |
| x-request-id | Deprecated for reading Bifrost's request ID; use x-bifrost-request-id. Carries the same value unless the provider answers with its own x-request-id (OpenAI does), in which case it is the provider's request ID. |

The same trace_id and request_id appear as fields on Bifrost's structured access logs, so the value returned to the caller can be searched directly in your log store.

## Request ID (cont. 1)

> [!NOTE]
>
> Provider response headers are forwarded to the caller, except the x-bifrost-* names Bifrost writes itself. When the upstream is another Bifrost gateway, its x-bifrost-* headers describe its own hop and are not forwarded, so they can never replace this gateway's request ID, trace ID or routing headers. Every header the gateway adds is listed in [Response Headers](by-subject/bifrost/providers/bifrost-providers-response-headers.md).
