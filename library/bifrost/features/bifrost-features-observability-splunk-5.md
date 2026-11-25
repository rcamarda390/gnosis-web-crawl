---
title: "Splunk: Metrics reference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/splunk.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Splunk: Metrics reference."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-splunk.md
  - by-subject/bifrost/features/bifrost-features-observability-splunk-4.md
  - by-subject/bifrost/features/bifrost-features-observability-splunk-6.md
---

# Splunk

> Source: https://docs.getbifrost.ai/features/observability/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Splunk: Metrics reference.

## Metrics reference

With enable_metrics on, the connector emits the following metrics to the metrics index. Metric names match the Bifrost metric contract used across connectors.

| Metric | Description | Dimensions |
| - | - | - |
| bifrost.requests.total | Total LLM requests | provider, model, method |
| bifrost.success.total | Successful requests | provider, model, method |
| bifrost.errors.total | Failed requests | provider, model, method, status\_code, reason |
| bifrost.latency.seconds | Request latency | provider, model, method |
| bifrost.tokens.input | Input/prompt tokens | provider, model |
| bifrost.tokens.output | Output/completion tokens | provider, model |
| bifrost.tokens.total | Total tokens (input + output) | provider, model |
| bifrost.request.cost.usd | Per-request cost in USD | provider, model |
| bifrost.cache.hits | Cache hits | provider, model, cache\_type |
| bifrost.stream.first_token_latency | Time to first token (streaming) | provider, model |
| bifrost.stream.inter_token_latency | Inter-token latency (streaming) | provider, model |
| bifrost.mcp.client.operation.duration | Duration of an MCP tool call | mcp\_method, mcp\_tool\_name, network\_transport, error\_type, and attribution |
| bifrost.a2a.client.operation.duration | Agent Gateway operation duration in seconds | operation, method, upstream\_transport, error\_type, and governance attribution; see Agent Gateway. |

Every metric also carries your configured custom_fields and the scalar attribution dimensions.

## Error dimensions

bifrost.errors.total carries two error dimensions, mirroring bifrost_error_requests_total on the [Prometheus](by-subject/bifrost/features/bifrost-features-observability-prometheus.md) and [OTel](by-subject/bifrost/features/bifrost-features-observability-otel.md) sides.

status_code is the status the failure resolves to. For a failure answered over HTTP that is the status the caller received, and it includes the 500s Bifrost raises internally — a request that fails during conversion or on an unparseable provider response has no upstream status of its own. For an error delivered inside an already-committed stream the caller saw HTTP 200 and the error in the event body, so this is the status the failure would have carried, not the wire status. Alert on this.

reason is a per-provider vocabulary kept for existing dashboards and is deprecated; it resolves from bifrost.error.type, then gen_ai.error.type, then gen_ai.error.code, then unknown. Prefer status_code, or the normalized bifrost.error.type on the span.

> [!NOTE]
>
> Before Bifrost 2.2.2 these internally-raised failures were tagged status_code:unknown, so 5xx dashboards under-counted them. If you have alerts or dashboards keyed on status_code:unknown, repoint them — that value is now emitted only for a span carrying no status at all.

## Controlling exported content

By default, events include prompt and response content. Because Splunk is priced on ingest volume, set disable_content_logging: true to drop message content from events before they are sent:

```json theme={null}
{
  "name": "splunk",
  "config": {
    "endpoint": "https://localhost:8088",
    "disable_content_logging": true
  }
}
```

Input and output messages, prompt/instructions, embedding inputs, reasoning, and tool definitions/calls/results are dropped. Metadata is still exported (model, provider, tokens, cost, latency, status, and attribution), so metrics and dashboards are unaffected.

> [!WARNING]
>
> This flag is independent of the global client.disable_content_logging, which governs the Bifrost log store only. Setting the client flag does not stop content from reaching Splunk; set disable_content_logging on the Splunk connector as well.
>
> It also does not cover attribution identifiers, which remain on events and metrics. Values captured via request_headers are attached regardless of this flag, so only enable header capture for headers you intend to export. Prefer an explicit allowlist of exact header names: wildcard patterns (*, x-custom-*) can export sensitive headers such as Authorization.
