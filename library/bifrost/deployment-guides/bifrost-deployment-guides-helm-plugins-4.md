---
title: "Plugins: Plugins (continued 6)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Plugins (continued 6)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins-5.md
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Plugins (continued 6).

## Plugins (continued 6)

> [tab] OpenTelemetry
>
> ### OpenTelemetry (OTel)
>
> Sends distributed traces and push-based metrics to any OTLP-compatible collector (Jaeger, Tempo, Honeycomb, etc.).
>
> | Parameter | Description | Default |
> | - | - | - |
> | bifrost.plugins.otel.enabled | Enable OTel tracing | false |
> | bifrost.plugins.otel.config.service_name | Service name in traces | "bifrost" |
> | bifrost.plugins.otel.config.traces_enabled | Export traces (set false for a metrics-only profile; collector_url then not required) | true |
> | bifrost.plugins.otel.config.collector_url | OTLP collector endpoint (required when traces enabled) | "" |
> | bifrost.plugins.otel.config.trace_type | Trace type (genai_extension, vercel, or open_inference); required when traces enabled | "genai_extension" |
> | bifrost.plugins.otel.config.protocol | Transport protocol (grpc or http), shared by traces and metrics; required when traces or metrics enabled | "grpc" |
> | bifrost.plugins.otel.config.metrics_enabled | Enable OTLP push-based metrics | false |
> | bifrost.plugins.otel.config.metrics_endpoint | OTLP metrics endpoint; required when metrics_enabled | "" |
> | bifrost.plugins.otel.config.metrics_push_interval | Push interval in seconds | 15 |
> | bifrost.plugins.otel.config.headers | Custom headers sent to both the trace and metrics endpoints | {} |
> | bifrost.plugins.otel.config.trace_headers | Extra headers sent only to the trace endpoint, overlaid on headers | {} |
> | bifrost.plugins.otel.config.metrics_headers | Extra headers sent only to the metrics endpoint, overlaid on headers | {} |
> | bifrost.plugins.otel.config.insecure | Skip TLS verification | false |
> | bifrost.plugins.otel.config.tls_ca_cert | Path to CA cert for TLS | "" |
>
> ```yaml theme={null}
> # otel-values.yaml
> image:
>   tag: "v1.4.11"
>
> bifrost:
>   plugins:
>     otel:
>       enabled: true
>       config:
>         service_name: "bifrost-production"

## Plugins (continued 7)

>         collector_url: "otel-collector.observability.svc.cluster.local:4317"
>         trace_type: "genai_extension"
>         protocol: "grpc"
>         insecure: true        # set false in production with a proper cert
>         metrics_enabled: true
>         metrics_endpoint: "otel-collector.observability.svc.cluster.local:4317"
>         metrics_push_interval: 15
>         headers:
>           x-honeycomb-team: "env.HONEYCOMB_API_KEY"
> ```
>
> ```bash theme={null}
> helm upgrade bifrost bifrost/bifrost --reuse-values -f otel-values.yaml
> ```
>
> With authentication headers from a Kubernetes Secret:
>
> ```bash theme={null}
> kubectl create secret generic otel-credentials \
>   --from-literal=api-key='your-honeycomb-or-grafana-key'
> ```
>
> ```yaml theme={null}
> bifrost:
>   plugins:
>     otel:
>       enabled: true
>       config:
>         collector_url: "api.honeycomb.io:443"
>         protocol: "grpc"
>         headers:
>           x-honeycomb-team: "env.OTEL_API_KEY"
>
>   providerSecrets:
>     otel-key:
>       existingSecret: "otel-credentials"
>       key: "api-key"
>       envVar: "OTEL_API_KEY"
> ```
