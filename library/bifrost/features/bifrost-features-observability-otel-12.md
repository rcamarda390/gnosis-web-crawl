---
title: "OpenTelemetry (OTel): Pushed Metrics"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenTelemetry (OTel): Pushed Metrics."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-11.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-13.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenTelemetry (OTel): Pushed Metrics.

## Pushed Metrics

These are the same Prometheus-style metrics from the telemetry plugin, pushed via OTLP protocol to a central collector:

## Pushed Metrics (cont. 1)

| Metric | Type | Description |
| - | - | - |
| bifrost_upstream_requests_total | Counter | Total requests to upstream providers |
| bifrost_success_requests_total | Counter | Successful upstream requests |
| bifrost_error_requests_total | Counter | Error requests, labelled by status_code |
| bifrost_input_tokens_total | Counter | Total input tokens |
| bifrost_output_tokens_total | Counter | Total output tokens |
| bifrost_cache_hits_total | Counter | Cache hits |
| bifrost_cache_read_input_tokens_total | Counter | Provider-side prompt-cache read (cached) input tokens, billed by the provider at a reduced rate |
| bifrost_cache_write_input_tokens_total | Counter | Provider-side prompt-cache creation (write) input tokens |
| bifrost_cache_write_input_tokens_5m_total | Counter | Cache-write input tokens with a 5-minute TTL (Anthropic only). Subset of bifrost_cache_write_input_tokens_total — do not sum with it |
| bifrost_cache_write_input_tokens_1h_total | Counter | Cache-write input tokens with a 1-hour TTL (Anthropic only). Subset of bifrost_cache_write_input_tokens_total — do not sum with it |
| bifrost_cost_total | Counter | Total cost in USD |
| bifrost_upstream_latency_seconds | Histogram | Upstream request latency |
| bifrost_overhead_latency_microseconds | Histogram | Total Bifrost overhead per request in microseconds (excludes upstream provider time) |
| bifrost_overhead_component_microseconds | Histogram | That overhead split by internal component via the overhead_component attribute. Opt-in per profile via overhead_breakdown_enabled, and populated only when tracing is active — see Overhead breakdown |
| bifrost_stream_first_token_latency_seconds | Histogram | Time to first token |
| bifrost_stream_inter_token_latency_seconds | Histogram | Inter-token latency |
| bifrost_request_retries | Histogram | Retries used per request (observed once per request) |

## Pushed Metrics (cont. 2)

| Metric | Type | Description |
| - | - | - |
| mcp.client.operation.duration | Histogram | MCP request duration observed by the client (see Metrics Push for dimensions) |
| a2a.client.operation.duration | Histogram | Agent Gateway operation duration in seconds; see Agent Gateway for dimensions. |
| http_requests_total | Counter | Total HTTP requests |
| http_request_duration_seconds | Histogram | HTTP request duration |
| http_request_size_bytes | Histogram | HTTP request body size |
| http_response_size_bytes | Histogram | HTTP response body size |

> [!NOTE]
>
> Before Bifrost 2.2.2, a failure Bifrost raised itself — a request-conversion error, or an empty or unparseable provider response — carried no status of its own and was labelled status_code="unknown", even though the caller received a 500. 5xx dashboards and alerts under-counted these. They are now labelled status_code="500", and the counter gained an error_type attribute matching the Prometheus one; repoint anything keyed on status_code="unknown". See [Error Types](by-subject/bifrost/features/bifrost-features-observability-prometheus.md) for the error_type vocabulary.

> Note: Size metrics are only recorded when the Content-Length header is present. Requests or responses without it (e.g., chunked transfer encoding, streaming responses) do not produce data points in these histograms.
