---
title: "Plugins: Plugins (continued 4)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: Plugins (continued 4)."
relates_to: ["bifrost-deployment-guides-helm-plugins", "bifrost-deployment-guides-helm-plugins-2", "bifrost-deployment-guides-helm-plugins-4"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: Plugins (continued 4).

## Plugins (continued 4)

    ```yaml theme={null}
    # semantic-cache-values.yaml
    image:
      tag: "v1.4.11"

    vectorStore:
      enabled: true
      type: weaviate
      weaviate:
        enabled: true
        persistence:
          size: 20Gi

    bifrost:
      plugins:
        semanticCache:
          enabled: true
          config:
            provider: "openai"
            keys:
              - value: "env.SEMANTIC_CACHE_OPENAI_KEY"
                weight: 1
            embedding_model: "text-embedding-3-small"
            dimension: 1536
            threshold: 0.85
            ttl: "1h"
            conversation_history_threshold: 5
            cache_by_model: true
            cache_by_provider: true

      providerSecrets:
        semantic-cache-key:
          existingSecret: "semantic-cache-secret"
          key: "openai-key"
          envVar: "SEMANTIC_CACHE_OPENAI_KEY"
    ```

    ```bash theme={null}
    helm install bifrost bifrost/bifrost -f semantic-cache-values.yaml
    ```

    **Direct / hash mode** (no embedding provider needed):

    ```yaml theme={null}
    bifrost:
      plugins:
        semanticCache:
          enabled: true
          config:
            dimension: 1          # triggers hash-based exact matching
            ttl: "30m"
            cache_by_model: true
            cache_by_provider: true
    ```

    <Note>
      The vector store (`vectorStore.*`) must be configured and enabled for semantic mode. Direct/hash mode works without a vector store but still requires a storage backend.
    </Note>
  </Tab>

  <Tab title="OpenTelemetry">
    ### OpenTelemetry (OTel)

    Sends distributed traces and push-based metrics to any OTLP-compatible collector (Jaeger, Tempo, Honeycomb, etc.).

## Plugins (continued 5)

    | Parameter | Description | Default |
    | - | - | - |
    | `bifrost.plugins.otel.enabled` | Enable OTel tracing | `false` |
    | `bifrost.plugins.otel.config.service_name` | Service name in traces | `"bifrost"` |
    | `bifrost.plugins.otel.config.traces_enabled` | Export traces (set `false` for a metrics-only profile; `collector_url` then not required) | `true` |
    | `bifrost.plugins.otel.config.collector_url` | OTLP collector endpoint (required when traces enabled) | `""` |
    | `bifrost.plugins.otel.config.trace_type` | Trace type (`genai_extension`, `vercel`, or `open_inference`); required when traces enabled | `"genai_extension"` |
    | `bifrost.plugins.otel.config.protocol` | Transport protocol (`grpc` or `http`), shared by traces and metrics; required when traces or metrics enabled | `"grpc"` |
    | `bifrost.plugins.otel.config.metrics_enabled` | Enable OTLP push-based metrics | `false` |
    | `bifrost.plugins.otel.config.metrics_endpoint` | OTLP metrics endpoint; required when `metrics_enabled` | `""` |
    | `bifrost.plugins.otel.config.metrics_push_interval` | Push interval in seconds | `15` |
    | `bifrost.plugins.otel.config.headers` | Custom headers sent to both the trace and metrics endpoints | `{}` |
    | `bifrost.plugins.otel.config.trace_headers` | Extra headers sent only to the trace endpoint, overlaid on `headers` | `{}` |
    | `bifrost.plugins.otel.config.metrics_headers` | Extra headers sent only to the metrics endpoint, overlaid on `headers` | `{}` |
    | `bifrost.plugins.otel.config.insecure` | Skip TLS verification | `false` |
    | `bifrost.plugins.otel.config.tls_ca_cert` | Path to CA cert for TLS | `""` |
