---
title: "Plugins: Plugin Array Structure (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: Plugin Array Structure (cont. 1)."
relates_to: ["bifrost-deployment-guides-config-json-plugins", "bifrost-deployment-guides-config-json-plugins-3"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: Plugin Array Structure (cont. 1).

## Plugin Array Structure (cont. 1)

    | Field | Required | Default | Description |
    | - | - | - | - |
    | `config.dimension` | Yes | - | Embedding dimension. Use `1` for hash-based (exact) caching without an embedding provider |
    | `config.provider` | No | - | Provider for generating embeddings (required for semantic mode) |
    | `config.embedding_model` | No | - | Model for embeddings (required when `provider` is set) |
    | `config.threshold` | No | `0.8` | Cosine similarity threshold for a cache hit (0.0–1.0) |
    | `config.ttl` | No | `300` | Cache entry TTL in seconds (or a duration string like `"1h"`) |
    | `config.cache_by_model` | No | `true` | Include model in cache key |
    | `config.cache_by_provider` | No | `true` | Include provider in cache key |
    | `config.exclude_system_prompt` | No | `false` | Exclude system prompt from cache key |
    | `config.conversation_history_threshold` | No | `3` | Skip caching for requests with more messages than this |
    | `config.default_cache_key` | No | - | Default cache key when no `x-bf-cache-key` header is sent |

    **Semantic mode** (embedding-based similarity search):

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "semantic_cache",
          "enabled": true,
          "config": {
            "provider": "openai",
            "embedding_model": "text-embedding-3-small",
            "dimension": 1536,
            "threshold": 0.85,
            "ttl": 300,
            "cache_by_model": true,
            "cache_by_provider": true
          }
        }
      ]
    }
    ```

    **Hash mode** (exact-match caching, no embedding provider needed):

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "semantic_cache",
          "enabled": true,
          "config": {
            "dimension": 1,
            "ttl": 1800
          }
        }
      ]
    }
    ```

## Plugin Array Structure (cont. 2)

    <Note>
      You must also configure a `vector_store` in `config.json`. See [Storage - vector\_store](/deployment-guides/config-json/storage#vector_store).
    </Note>
  </Tab>

  <Tab title="OpenTelemetry">
    ### OpenTelemetry (OTel)

    Exports distributed traces to any OTel-compatible collector (Jaeger, Zipkin, Tempo, Datadog via OTLP, etc.).

    | Field | Required | Default | Description |
    | - | - | - | - |
    | `config.traces_enabled` | No | `true` | Export traces. Set `false` for a metrics-only profile; `collector_url` is then not required |
    | `config.collector_url` | Yes (if traces enabled) | - | OTLP collector endpoint |
    | `config.trace_type` | Yes (if traces enabled) | - | Trace format: `"genai_extension"`, `"vercel"`, or `"open_inference"` |
    | `config.protocol` | Yes (when traces or metrics enabled) | - | `"http"` or `"grpc"` (used by both traces and metrics) |
    | `config.service_name` | No | `"bifrost"` | Service name reported to the collector |
    | `config.metrics_enabled` | No | `false` | Enable push-based OTLP metrics export |
    | `config.metrics_endpoint` | Yes (if `metrics_enabled`) | - | OTLP metrics endpoint URL |
    | `config.metrics_push_interval` | No | `15` | Metrics push interval in seconds |
    | `config.headers` | No | - | Custom headers sent to both the trace and metrics endpoints (supports `env.` prefix) |
    | `config.trace_headers` | No | - | Extra headers sent only to the trace endpoint, overlaid on `headers` (supports `env.` prefix) |
    | `config.metrics_headers` | No | - | Extra headers sent only to the metrics endpoint, overlaid on `headers` (supports `env.` prefix) |
    | `config.insecure` | No | `false` | Skip TLS verification |
    | `config.tls_ca_cert` | No | - | Path to TLS CA certificate |
    | `config.plugin_span_filter` | No | - | Filter which plugin hook spans are exported. See [Filtering Plugin Spans](/features/observability/otel#filtering-plugin-spans) |
