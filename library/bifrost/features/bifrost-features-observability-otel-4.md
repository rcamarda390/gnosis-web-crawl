---
title: "OpenTelemetry (OTel): Setup (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenTelemetry (OTel): Setup (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-3.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-5.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenTelemetry (OTel): Setup (cont. 1).

## Setup (cont. 1)

> [tab] config.json
>
> For Gateway mode, configure via config.json:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "http://localhost:4318/v1/traces",
>         "trace_type": "genai_extension",
>         "protocol": "http",
>         "headers": {
>           "Authorization": "env.OTEL_API_KEY"
>         }
>       }
>     }
>   ]
> }
> ```
>
> If you need to connect to an OTEL collector that requires TLS, configure tls_ca_cert and set insecure mode to false:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "enabled": true,
>       "name": "otel",
>       "config": {
>         "service_name": "bifrost",
>         "collector_url": "localhost:4317",
>         "trace_type": "genai_extension",
>         "protocol": "grpc",
>         "insecure": false,
>         "tls_ca_cert": "/path/to/your/ca.cert",
>         "headers": {
>           "Authorization": "env.OTEL_API_KEY"
>         }
>       }
>     }
>   ]
> }
> ```

## Setup (cont. 2)

> [tab] config.json (v1.5.8+)
>
> For Gateway mode, configure via config.json:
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
>             "collector_url": "http://localhost:4318/v1/traces",
>             "trace_type": "genai_extension",
>             "protocol": "http",
>             "headers": {
>               "Authorization": "env.OTEL_API_KEY"
>             }
>           }
>         ]
>       }
>     }
>   ]
> }
> ```
>
> If you need to connect to an OTEL collector that requires TLS, configure tls_ca_cert and set insecure mode to false:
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
>             "collector_url": "localhost:4317",
>             "trace_type": "genai_extension",
>             "protocol": "grpc",
>             "insecure": false,
>             "tls_ca_cert": "/path/to/your/ca.cert",
>             "headers": {
>               "Authorization": "env.OTEL_API_KEY"
>             }
>           }
>         ]
>       }
>     }
>   ]
> }
> ```

With protocol: "http", the endpoint URL decides the transport: an https:// endpoint
is sent over TLS and an http:// endpoint over plain HTTP. insecure only controls
whether the collector's certificate is verified, so leaving it at its default still
exports over TLS to an https:// endpoint. Set it to false to require a valid
certificate, optionally alongside tls_ca_cert for a private CA.

## Quick Start with Docker

Get started quickly with a complete observability stack using the included Docker Compose configuration:
