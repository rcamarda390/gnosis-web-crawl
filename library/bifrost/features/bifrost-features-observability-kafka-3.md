---
title: "Kafka: Capturing request headers"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/kafka.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Kafka: Capturing request headers."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-kafka.md
  - by-subject/bifrost/features/bifrost-features-observability-kafka-2.md
  - by-subject/bifrost/features/bifrost-features-observability-kafka-4.md
---

# Kafka

> Source: https://docs.getbifrost.ai/features/observability/kafka.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Kafka: Capturing request headers.

## Capturing request headers

By default, no request headers are embedded in the trace payload. Set request_headers to a list of header name patterns to include:

```json theme={null}
{
  "request_headers": ["x-tenant-id", "x-request-source", "x-custom-*"]
}
```

Patterns support exact names and wildcards: x-custom-* captures all headers with that prefix. * captures every header including Authorization — use with caution.

Captured headers appear under RequestHeaders in the published JSON.

## Excluding attributes

Some span attributes are large and not needed downstream. Tool definitions are a common example. List the attribute names you want left out:

```json theme={null}
{
  "excluded_attributes": ["gen_ai.request.tools"]
}
```

Names are matched exactly, as they appear in the exported payload. A name that does not match any attribute is ignored, so a typo silently has no effect. Check the spelling against a payload you have already received.

> [!NOTE]
>
> This is different from plugin_span_filter, which chooses which plugin spans to publish. Use excluded_attributes to drop individual attributes from the spans you do publish.

## Filtering plugin spans

By default every plugin hook generates a span in the trace, which can add significant noise (e.g. 8 built-in plugins × 2 hooks = 16 spans per request). Use plugin_span_filter to control which plugin spans are published. It selects whole spans by plugin name, not individual attributes. To drop an attribute, see Excluding attributes:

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
| include | Publish spans only for the listed plugins |
| exclude | Publish spans for all plugins except those listed |

Plugin names match the <name> segment in span names like plugin.<name>.prerequesthook, plugin.<name>.prehook, and plugin.<name>.posthook. Use the Configure Plugin Tracing button on the Kafka connector page in the UI to toggle individual plugins instead of editing config directly.

When a plugin span is filtered out, its children are automatically re-parented to the nearest surviving ancestor so the span tree stays connected.

## Trace payload format

Each Kafka message value is a JSON-serialized trace. The message key is the TraceID.

The RootSpan is the inbound HTTP request span. The Spans array contains every span in the trace — including the root span as its first element — followed by plugin hook spans and the llm.call span. RequestHeaders and PluginLogs are null when no headers are captured and no plugin logs were emitted.
