---
title: "OpenTelemetry (OTel): Quick Start with Docker (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenTelemetry (OTel): Quick Start with Docker (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-5.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-7.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenTelemetry (OTel): Quick Start with Docker (cont. 2).

## Quick Start with Docker (cont. 2)

This launches:

* OTel Collector - Receives traces on ports 4317 (gRPC) and 4318 (HTTP)
* Tempo - Distributed tracing backend
* Prometheus - Metrics collection
* Grafana - Visualization dashboard

Access Grafana at http://localhost:3000 (default credentials: admin/admin)

Okta Applications page

## Popular Platform Integrations

> [tab] Grafana Cloud
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "https://otlp-gateway-prod-us-central-0.grafana.net/otlp",
>         "trace_type": "genai_extension",
>         "protocol": "http",
>         "headers": {
>           "Authorization": "env.GRAFANA_CLOUD_API_KEY"
>         }
>       }
>     }
>   ]
> }
> ```
>
> Set environment variable:
>
> ```bash theme={null}
> export GRAFANA_CLOUD_API_KEY="Basic <your-base64-encoded-token>"
> ```

> [tab] Datadog
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "https://trace.agent.datadoghq.com",
>         "trace_type": "genai_extension",
>         "protocol": "http",
>         "headers": {
>           "DD-API-KEY": "env.DATADOG_API_KEY"
>         }
>       }
>     }
>   ]
> }
> ```
>
> Set environment variable:
>
> ```bash theme={null}
> export DATADOG_API_KEY="your-datadog-api-key"
> ```

> [tab] New Relic
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "https://otlp.nr-data.net:4318",
>         "trace_type": "genai_extension",
>         "protocol": "http",
>         "headers": {
>           "api-key": "env.NEW_RELIC_LICENSE_KEY"
>         }
>       }
>     }
>   ]
> }
> ```
>
> Set environment variable:
>
> ```bash theme={null}
> export NEW_RELIC_LICENSE_KEY="your-license-key"
> ```

## Popular Platform Integrations (cont. 1)

> [tab] Honeycomb
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "https://api.honeycomb.io",
>         "trace_type": "genai_extension",
>         "protocol": "http",
>         "headers": {
>           "x-honeycomb-team": "env.HONEYCOMB_API_KEY",
>           "x-honeycomb-dataset": "bifrost-traces"
>         }
>       }
>     }
>   ]
> }
> ```
>
> Set environment variable:
>
> ```bash theme={null}
> export HONEYCOMB_API_KEY="your-api-key"
> ```
