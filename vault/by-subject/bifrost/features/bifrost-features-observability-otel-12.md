---
title: "OpenTelemetry (OTel): Pushed Metrics (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Pushed Metrics (cont. 2)."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-11", "bifrost-features-observability-otel-13"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Pushed Metrics (cont. 2).

## Pushed Metrics (cont. 2)

| Metric | Type | Description |
| - | - | - |
| `mcp.client.operation.duration` | Histogram | MCP request duration observed by the client (see [Metrics Push](#metrics-push-cluster-mode) for dimensions) |
| `http_requests_total` | Counter | Total HTTP requests |
| `http_request_duration_seconds` | Histogram | HTTP request duration |
| `http_request_size_bytes` | Histogram | HTTP request body size |
| `http_response_size_bytes` | Histogram | HTTP response body size |

> **Note:** Size metrics are only recorded when the `Content-Length` header is present. Requests or responses without it (e.g., chunked transfer encoding, streaming responses) do not produce data points in these histograms.

## Overhead breakdown

`bifrost_overhead_component_microseconds` decomposes the same overhead measured by `bifrost_overhead_latency_microseconds` into per-component histograms, sharing its bucket boundaries. It carries the same base attributes plus an `overhead_component` attribute naming the internal component, so summing every component for a given attribute set reconstructs the scalar total.

`overhead_component` takes one of a fixed set of ten values, each rolling the individual pipeline spans up into a category. These match the categories the Bifrost UI's [log-detail overhead breakdown](/features/observability/latency-breakdown) groups into, so the metric and the UI agree:

| Value | UI label | Component |
| - | - | - |
| `serialization` | Serialization | JSON parsing and encoding at the request edges (request/response unmarshal and marshal) |
| `conversion` | Conversion | Translating between Bifrost's unified schema and the provider's native shape, including per-chunk stream conversion |
| `plugins` | Plugins | All plugin hook spans combined, across every configured plugin |
| `middleware` | Middleware | HTTP transport auth and access-control middleware |
| `routing` | Key selection | Selecting which provider API key to use (key-pool lookup and key selection) |
| `processing` | Processing | Internal pipeline glue: request setup, pre/post-hook loops, worker setup and handoff, queue wait, and attribute population |
| `networking` | Networking | Handling between client, gateway, and provider: provider-side processing, request context, response headers, response finalize, request signing, and credential fetch |
| `streaming` | Client delivery | Streaming egress: backpressure and writing chunks back to the client |
| `miscellaneous` | Miscellaneous | Small glue work not worth its own span, plus the residual overhead not attributed to any phase span |
| `other` | Other | Any unmapped bucket (its presence signals a new bucket needs a category) |

## Overhead breakdown (cont. 1)

The set is bounded, so the list above is exhaustive.

The metric is **off by default**. Enable it per profile with `overhead_breakdown_enabled` (a sibling of `metrics_enabled`, under the profile's Metrics section), or toggle **Enable Overhead Breakdown** on the Metrics tab of the **Observability → OpenTelemetry** page in the UI.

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
            "metrics_enabled": true,
            "metrics_endpoint": "http://otel-collector:4318/v1/metrics",
            "overhead_breakdown_enabled": true
          }
        ]
      }
    }
  ]
}
```

<Note>
  The breakdown is computed from completed trace spans, so it only populates when tracing/observability is active for the request. With tracing off, `bifrost_overhead_component_microseconds` stays empty even when `overhead_breakdown_enabled` is on.
</Note>
