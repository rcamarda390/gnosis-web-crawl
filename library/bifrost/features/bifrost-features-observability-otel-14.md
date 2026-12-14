---
title: "OpenTelemetry (OTel): Custom labels"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenTelemetry (OTel): Custom labels."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-13.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-15.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenTelemetry (OTel): Custom labels.

## Custom labels

custom_labels adds your own dimensions to the pushed metrics, such as an internal application ID or an environment name. List the label names on the profile, and Bifrost fills each one per request.

Set it per profile with custom_labels (a sibling of metrics_enabled), or enter the names in the Custom Labels field on the Metrics tab of the Observability → OpenTelemetry page in the UI.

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
            "protocol": "http",
            "traces_enabled": false,
            "metrics_enabled": true,
            "metrics_endpoint": "http://otel-collector:4318/v1/metrics",
            "custom_labels": ["app_id", "environment"]
          }
        ]
      }
    }
  ]
}
```

Each label takes its value from the first source that has one:

1. A request header. Send x-bf-dim-<label> with the request.
2. A plugin. A [custom plugin](by-subject/bifrost/plugins/bifrost-plugins-getting-started.md) can compute the value, for example from several request headers, and store it on the request context under the label name.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-dim-app_id: billing" \
  -H "x-bf-dim-environment: production" \
  -d '{
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

```go theme={null}
// In a plugin's PreLLMHook
ctx.SetValue(schemas.BifrostContextKey("app_id"), "billing")
```

Things to know:

## Custom labels (cont. 1)

* The labels are added to every metric in Pushed Metrics except the http_* ones.
* A label with no value for a request is exported as an empty string, so every data point of a metric has the same label set.
* A value set by a plugin applies to model requests. For MCP and Agent Gateway metrics, send the x-bf-dim-* header.
* A name that Bifrost already uses as a label, such as model or status_code, is ignored.

> [!WARNING]
>
> Every distinct value of a custom label creates a new metric series. Use labels with a bounded set of values (application, environment, tenant tier), not request or user IDs.

## OTEL Collector Configuration

Configure your OTEL Collector to receive OTLP metrics and export to your preferred backend (Datadog, Prometheus, etc.):

```yaml theme={null}
receivers:
  otlp:
    protocols:
      grpc:
        endpoint: 0.0.0.0:4317
      http:
        endpoint: 0.0.0.0:4318

processors:
  batch:
    timeout: 10s
    send_batch_size: 1000

exporters:
  # For Datadog
  datadog:
    api:
      key: ${DD_API_KEY}

  # Or for Prometheus remote write
  prometheusremotewrite:
    endpoint: "http://prometheus:9090/api/v1/write"

service:
  pipelines:
    metrics:
      receivers: [otlp]
      processors: [batch]
      exporters: [datadog]  # or prometheusremotewrite
```

## Why Push vs Pull?

| Aspect | Pull (/metrics scrape) | Push (OTEL metrics) |
| - | - | - |
| Load balancer | May miss nodes | All nodes push |
| Service discovery | Required | Not required |
| Scraper configuration | Per-node endpoints | Single collector |
| Cluster aggregation | Query-side sum() | Collector handles it |

For single-node deployments, pull-based /metrics scraping works well. For multi-node clusters, push-based metrics ensures all nodes are captured.

## Automatic Span Management

* Spans are tracked with a 20-minute TTL using an efficient sync.Map implementation
* Automatic cleanup prevents memory leaks for long-running processes
* Handles streaming requests with accumulator for chunked responses

## Async Emission

All span emissions happen asynchronously in background goroutines:

```go theme={null}
// Zero impact on request latency
go func() {
    p.client.Emit(ctx, spans)
}()
```

## Streaming Support

The plugin accumulates streaming chunks and emits a single complete span when the stream finishes, providing accurate token counts and costs.
