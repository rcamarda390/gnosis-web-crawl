---
title: "Plugins: Plugin Array Structure (cont. 3)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Plugins: Plugin Array Structure (cont. 3)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-plugins-4.md
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Plugins: Plugin Array Structure (cont. 3).

## Plugin Array Structure (cont. 3)

> [tab] OpenTelemetry
>
> ### OpenTelemetry (OTel)
>
> Exports distributed traces to any OTel-compatible collector (Jaeger, Zipkin, Tempo, Datadog via OTLP, etc.).
>
> | Field | Required | Default | Description |
> | - | - | - | - |
> | config.traces_enabled | No | true | Export traces. Set false for a metrics-only profile; collector_url is then not required |
> | config.collector_url | Yes (if traces enabled) | - | OTLP collector endpoint |
> | config.trace_type | Yes (if traces enabled) | - | Trace format: "genai_extension", "vercel", or "open_inference" |
> | config.protocol | Yes (when traces or metrics enabled) | - | "http" or "grpc" (used by both traces and metrics) |
> | config.service_name | No | "bifrost" | Service name reported to the collector |
> | config.metrics_enabled | No | false | Enable push-based OTLP metrics export |
> | config.metrics_endpoint | Yes (if metrics_enabled) | - | OTLP metrics endpoint URL |
> | config.metrics_push_interval | No | 15 | Metrics push interval in seconds |
> | config.custom_labels | No | - | Extra label names added to pushed metrics, filled per request from the x-bf-dim-<label> header or a plugin-set value. Requires metrics_enabled |
> | config.headers | No | - | Custom headers sent to both the trace and metrics endpoints (supports env. prefix) |
> | config.trace_headers | No | - | Extra headers sent only to the trace endpoint, overlaid on headers (supports env. prefix) |
> | config.metrics_headers | No | - | Extra headers sent only to the metrics endpoint, overlaid on headers (supports env. prefix) |
> | config.insecure | No | false | Skip TLS verification |
> | config.tls_ca_cert | No | - | Path to TLS CA certificate |
> | config.plugin_span_filter | No | - | Filter which plugin hook spans are exported. See [Filtering Plugin Spans](by-subject/bifrost/features/bifrost-features-observability-otel.md) |
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "otel",
>       "enabled": true,

## Plugin Array Structure (cont. 4)

>       "config": {
>         "collector_url": "http://otel-collector:4318",
>         "trace_type": "genai_extension",
>         "protocol": "http",
>         "service_name": "bifrost-gateway"
>       }
>     }
>   ]
> }
> ```
>
> With authentication headers:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "otel",
>       "enabled": true,
>       "config": {
>         "collector_url": "https://otel.example.com:4318",
>         "trace_type": "open_inference",
>         "protocol": "http",
>         "service_name": "bifrost",
>         "headers": {
>           "Authorization": "env.OTEL_AUTH_HEADER"
>         }
>       }
>     }
>   ]
> }
> ```
>
> With OTLP metrics export:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "otel",
>       "enabled": true,
>       "config": {
>         "collector_url": "http://otel-collector:4318",
>         "trace_type": "genai_extension",
>         "protocol": "http",
>         "metrics_enabled": true,
>         "metrics_endpoint": "http://otel-collector:4318/v1/metrics",
>         "metrics_push_interval": 30
>       }
>     }
>   ]
> }
> ```

> [tab] Maxim
>
> ### Maxim Observability
>
> Sends request traces to the [Maxim](https://www.getmaxim.ai) observability platform.
>
> | Field | Required | Description |
> | - | - | - |
> | config.api_key | Yes | Maxim API key (use env. prefix) |
> | config.log_repo_id | No | Default Maxim logger repository ID |
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "maxim",
>       "enabled": true,
>       "config": {
>         "api_key": "env.MAXIM_API_KEY",
>         "log_repo_id": "your-log-repo-id"
>       }
>     }
>   ]
> }
> ```
