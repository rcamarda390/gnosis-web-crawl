---
title: "Kafka: Capturing request headers"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/kafka.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Kafka: Capturing request headers."
relates_to: ["bifrost-features-observability-kafka", "bifrost-features-observability-kafka-2", "bifrost-features-observability-kafka-4"]
---

# Kafka

> Source: https://docs.getbifrost.ai/features/observability/kafka.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Kafka: Capturing request headers.

## Capturing request headers

By default, no request headers are embedded in the trace payload. Set `request_headers` to a list of header name patterns to include:

```json theme={null}
{
  "request_headers": ["x-tenant-id", "x-request-source", "x-custom-*"]
}
```

Patterns support exact names and wildcards: `x-custom-*` captures all headers with that prefix. `*` captures every header including `Authorization` — use with caution.

Captured headers appear under `RequestHeaders` in the published JSON.

## Filtering plugin spans

By default every plugin hook generates a span in the trace, which can add significant noise (e.g. 8 built-in plugins × 2 hooks = 16 spans per request). Use `plugin_span_filter` to control which plugin spans are published:

```json theme={null}
{
  "plugin_span_filter": {
    "mode": "exclude",
    "plugins": ["logging", "telemetry", "compat", "kafka"]
  }
}
```

| Mode | Behaviour |
| - | - |
| `include` | Publish spans only for the listed plugins |
| `exclude` | Publish spans for all plugins except those listed |

Plugin names match the `<name>` segment in span names like `plugin.<name>.prerequesthook`, `plugin.<name>.prehook`, and `plugin.<name>.posthook`. Use the **Configure Plugin Tracing** button on the Kafka connector page in the UI to toggle individual plugins instead of editing config directly.

When a plugin span is filtered out, its children are automatically re-parented to the nearest surviving ancestor so the span tree stays connected.

***

## Trace payload format

Each Kafka message value is a JSON-serialized trace. The message key is the `TraceID`.

The `RootSpan` is the inbound HTTP request span. The `Spans` array contains every span in the trace — including the root span as its first element — followed by plugin hook spans and the `llm.call` span. `RequestHeaders` and `PluginLogs` are `null` when no headers are captured and no plugin logs were emitted.
