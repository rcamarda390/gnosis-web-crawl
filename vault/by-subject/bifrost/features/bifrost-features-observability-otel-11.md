---
title: "OpenTelemetry (OTel): Example Configuration (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Example Configuration (cont. 1)."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-10", "bifrost-features-observability-otel-12"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Example Configuration (cont. 1).

## Example Configuration (cont. 1)

  <Tab title="gRPC Protocol (v1.5+)">
    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "profiles": [
              {
                "service_name": "bifrost",
                "enabled": true,
                "collector_url": "otel-collector:4317",
                "trace_type": "genai_extension",
                "protocol": "grpc",
                "metrics_enabled": true,
                "metrics_endpoint": "otel-collector:4317",
                "metrics_push_interval": 15
              }
            ]
          }
        }
      ]
    }
    ```
  </Tab>
</Tabs>

## Metrics-only mode

To push metrics without exporting any traces, set `traces_enabled: false` on the profile. The trace client is then never built and `collector_url` is not required — only the metrics fields are. Traces and metrics are independent toggles, so a profile can export traces only, metrics only, or both.

```json theme={null}
{
  "plugins": [
    {
      "enabled": true,
      "name": "otel",
      "config": {
        "profiles": [
          {
            "service_name": "bifrost",
            "traces_enabled": false,
            "protocol": "http",
            "metrics_enabled": true,
            "metrics_endpoint": "http://otel-collector:4318/v1/metrics",
            "metrics_push_interval": 15
          }
        ]
      }
    }
  ]
}
```

## Pushed Metrics

These are the same **Prometheus-style metrics** from the telemetry plugin, pushed via OTLP protocol to a central collector:

## Pushed Metrics (cont. 1)

| Metric | Type | Description |
| - | - | - |
| `bifrost_upstream_requests_total` | Counter | Total requests to upstream providers |
| `bifrost_success_requests_total` | Counter | Successful upstream requests |
| `bifrost_error_requests_total` | Counter | Error requests with status code labels |
| `bifrost_input_tokens_total` | Counter | Total input tokens |
| `bifrost_output_tokens_total` | Counter | Total output tokens |
| `bifrost_cache_hits_total` | Counter | Cache hits |
| `bifrost_cache_read_input_tokens_total` | Counter | Provider-side prompt-cache read (cached) input tokens, billed by the provider at a reduced rate |
| `bifrost_cache_write_input_tokens_total` | Counter | Provider-side prompt-cache creation (write) input tokens |
| `bifrost_cache_write_input_tokens_5m_total` | Counter | Cache-write input tokens with a 5-minute TTL (Anthropic only). Subset of `bifrost_cache_write_input_tokens_total` — do not sum with it |
| `bifrost_cache_write_input_tokens_1h_total` | Counter | Cache-write input tokens with a 1-hour TTL (Anthropic only). Subset of `bifrost_cache_write_input_tokens_total` — do not sum with it |
| `bifrost_cost_total` | Counter | Total cost in USD |
| `bifrost_upstream_latency_seconds` | Histogram | Upstream request latency |
| `bifrost_overhead_latency_microseconds` | Histogram | Total Bifrost overhead per request in microseconds (excludes upstream provider time) |
| `bifrost_overhead_component_microseconds` | Histogram | That overhead split by internal component via the `overhead_component` attribute. Opt-in per profile via `overhead_breakdown_enabled`, and populated only when tracing is active — see [Overhead breakdown](#overhead-breakdown) |
| `bifrost_stream_first_token_latency_seconds` | Histogram | Time to first token |
| `bifrost_stream_inter_token_latency_seconds` | Histogram | Inter-token latency |
| `bifrost_request_retries` | Histogram | Retries used per request (observed once per request) |
