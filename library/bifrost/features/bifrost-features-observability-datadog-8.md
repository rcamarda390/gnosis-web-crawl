---
title: "Datadog: Metrics Reference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Metrics Reference."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-7.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-9.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Metrics Reference.

## Metrics Reference

The plugin emits the following metrics to Datadog:

| Metric | Type | Description | Tags |
| - | - | - | - |
| bifrost.requests.total | Counter | Total LLM requests | provider, model, method |
| bifrost.success.total | Counter | Successful requests | provider, model, method |
| bifrost.errors.total | Counter | Failed requests | provider, model, method, status\_code, reason |
| bifrost.latency.seconds | Histogram | Request latency distribution | provider, model, method |
| bifrost.tokens.input | Counter | Input/prompt tokens consumed | provider, model |
| bifrost.tokens.output | Counter | Output/completion tokens generated | provider, model |
| bifrost.tokens.total | Counter | Total tokens (input + output) | provider, model |
| bifrost.request.cost.usd | Distribution | Per-request cost in USD | provider, model |
| bifrost.cache.hits | Counter | Cache hits | provider, model, cache\_type |
| bifrost.stream.first_token_latency | Histogram | Time to first token (streaming) | provider, model |
| bifrost.stream.inter_token_latency | Histogram | Inter-token latency (streaming) | provider, model |
| bifrost.mcp.client.operation.duration | Histogram | Duration of an MCP tool call (mirrors the OTel semconv mcp.client.operation.duration) | mcp\_method, mcp\_tool\_name, network\_transport, error\_type, virtual\_key\_id, virtual\_key\_name, team\_id, team\_name, customer\_id, customer\_name, business\_unit\_id, business\_unit\_name, project\_id, project\_name |
| bifrost.a2a.client.operation.duration | Histogram | Agent Gateway operation duration in seconds | operation, method, upstream\_transport, error\_type, and governance attribution; see Agent Gateway. |

## Error tags

bifrost.errors.total carries two error dimensions, mirroring bifrost_error_requests_total on the [Prometheus](by-subject/bifrost/features/bifrost-features-observability-prometheus.md) and [OTel](by-subject/bifrost/features/bifrost-features-observability-otel.md) sides.

status_code is the status the failure resolves to. For a failure answered over HTTP that is the status the caller received, and it includes the 500s Bifrost raises internally — a request that fails during conversion or on an unparseable provider response has no upstream status of its own. For an error delivered inside an already-committed stream the caller saw HTTP 200 and the error in the event body, so this is the status the failure would have carried, not the wire status. Alert on this.

reason is a per-provider vocabulary kept for existing dashboards and is deprecated; it resolves from bifrost.error.type, then gen_ai.error.type, then gen_ai.error.code, then unknown. Prefer status_code, or the normalized bifrost.error.type on the span.

> [!NOTE]
>
> Before Bifrost 2.2.2 these internally-raised failures were tagged status_code:unknown, so 5xx dashboards under-counted them. If you have alerts or dashboards keyed on status_code:unknown, repoint them — that value is now emitted only for a span carrying no status at all.
