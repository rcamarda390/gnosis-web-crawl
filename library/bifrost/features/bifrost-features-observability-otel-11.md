---
title: "OpenTelemetry (OTel): Configuration"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenTelemetry (OTel): Configuration."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-10.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-12.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenTelemetry (OTel): Configuration.

## Configuration

| Field | Type | Required | Description |
| - | - | - | - |
| metrics_enabled | boolean | ❌ No | Enable push-based metrics export (default: false) |
| metrics_endpoint | string \| EnvVar | ✅ Yes (if enabled) | OTLP metrics endpoint URL — supports env.VAR_NAME |
| metrics_push_interval | integer | ❌ No | Push interval in seconds (default: 15, range: 1-300) |
| metrics_headers | object | ❌ No | Extra headers sent only to the metrics endpoint, overlaid on headers. See Per-signal headers |
| overhead_breakdown_enabled | boolean | ❌ No | Export the per-component overhead histogram bifrost_overhead_component_microseconds. Requires metrics_enabled: true (no metric is exported otherwise). Default false. See Overhead breakdown |
| custom_labels | string[] | ❌ No | Extra label names added to the pushed metrics, filled per request. Requires metrics_enabled: true. See Custom labels |

> [!NOTE]
>
> The collector is dialed lazily, so an unreachable metrics endpoint never blocks Bifrost startup or request handling. Metrics that fail to push are dropped and retried on the next interval.

## Example Configuration

> [tab] HTTP Protocol
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "http://otel-collector:4318/v1/traces",
>         "trace_type": "genai_extension",
>         "protocol": "http",
>         "metrics_enabled": true,
>         "metrics_endpoint": "http://otel-collector:4318/v1/metrics",
>         "metrics_push_interval": 15
>       }
>     }
>   ]
> }
> ```

> [tab] HTTP Protocol (v1.5+)
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "profiles": [
>           {
>             "service_name": "bifrost",
>             "enabled": true,
>             "collector_url": "http://otel-collector:4318/v1/traces",
>             "trace_type": "genai_extension",
>             "protocol": "http",
>             "metrics_enabled": true,
>             "metrics_endpoint": "http://otel-collector:4318/v1/metrics",
>             "metrics_push_interval": 15
>           }
>         ]
>       }
>     }
>   ]
> }
> ```

> [tab] gRPC Protocol
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "otel-collector:4317",
>         "trace_type": "genai_extension",
>         "protocol": "grpc",
>         "metrics_enabled": true,
>         "metrics_endpoint": "otel-collector:4317",
>         "metrics_push_interval": 15
>       }
>     }
>   ]
> }
> ```

## Example Configuration (cont. 1)

> [tab] gRPC Protocol (v1.5+)
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "profiles": [
>           {
>             "service_name": "bifrost",
>             "enabled": true,
>             "collector_url": "otel-collector:4317",
>             "trace_type": "genai_extension",
>             "protocol": "grpc",
>             "metrics_enabled": true,
>             "metrics_endpoint": "otel-collector:4317",
>             "metrics_push_interval": 15
>           }
>         ]
>       }
>     }
>   ]
> }
> ```

## Metrics-only mode

To push metrics without exporting any traces, set traces_enabled: false on the profile. The trace client is then never built and collector_url is not required — only the metrics fields are. Traces and metrics are independent toggles, so a profile can export traces only, metrics only, or both.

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
