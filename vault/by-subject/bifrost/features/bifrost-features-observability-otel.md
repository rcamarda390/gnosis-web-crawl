---
title: "OpenTelemetry (OTel)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel)."
relates_to: ["bifrost-features-observability-otel-2"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel).

> Integrate with OpenTelemetry collectors for enterprise observability and distributed tracing

## Overview

<Frame>
  <img src="https://mintcdn.com/bifrost/HE3esZlo6PW0-gsx/media/grafana-otel-traces.png?fit=max&auto=format&n=HE3esZlo6PW0-gsx&q=85&s=59f4d1f541a4ff90c8c3a9949de316a4" alt="Okta Applications page" width="2196" height="1214" data-path="media/grafana-otel-traces.png" />
</Frame>

The **OTel plugin** enables seamless integration with OpenTelemetry Protocol (OTLP) collectors, allowing you to send LLM traces to your existing observability infrastructure. Connect Bifrost to platforms like Grafana Cloud, Datadog, New Relic, Honeycomb, or self-hosted collectors.

All traces follow OpenTelemetry semantic conventions, making it easy to correlate LLM operations with your broader application telemetry.

***

## Supported Trace Formats

The plugin supports multiple trace formats to match your observability platform:

| Format | Description | Use Case | Status |
| - | - | - | - |
| `genai_extension` | OpenTelemetry GenAI semantic conventions | **Recommended** - Standard OTel format with rich LLM metadata | ✅ Released |
| `vercel` | Vercel AI SDK format | For Vercel AI SDK compatibility | 🔄 Coming soon |
| `open_inference` | Arize OpenInference format | For Arize Phoenix and OpenInference tools | 🔄 Coming soon |

***

## Required Fields

| Field | Type | Required | Description |
| - | - | - | - |
| `service_name` | `string` | ❌ No | Service name to be used for tracing, defaults to `bifrost` |
| `traces_enabled` | `boolean` | ❌ No | Export traces for this profile (default: `true`). Set `false` for a [metrics-only profile](#metrics-only-mode); `collector_url` is then not required |
| `collector_url` | `string \| EnvVar` | ✅ Yes (if traces enabled) | OTLP collector endpoint URL — supports `env.VAR_NAME` |
| `trace_type` | `string` | ✅ Yes (if traces enabled) | One of: `genai_extension`, `vercel`, `open_inference` |
| `protocol` | `string` | ✅ Yes (when traces or metrics enabled) | Transport protocol: `http` or `grpc` (used by both traces and metrics) |
| `headers` | `object` | ❌ No | Custom headers sent to **both** the trace and metrics endpoints — values support `env.VAR_NAME` |
| `trace_headers` | `object` | ❌ No | Extra headers sent **only** to the trace endpoint, overlaid on `headers` (same key wins). See [Per-signal headers](#per-signal-headers) |
| `metrics_headers` | `object` | ❌ No | Extra headers sent **only** to the metrics endpoint, overlaid on `headers` (same key wins). See [Per-signal headers](#per-signal-headers) |
| `tls_ca_cert` | `string` | ❌ No | File path to client CA certificate for TLS. Optional. Works with both gRPC and HTTP protocol |
| `group_traces_by_session` | `boolean` | ❌ No | Group requests sharing the same `x-bf-session-id` into one trace (default: `false`). See [Grouping Traces by Session](#grouping-traces-by-session) |
| `disable_content_logging` | `boolean` | ❌ No | Drop message content from exported spans (default: `false`). See [Controlling Exported Content](#controlling-exported-content) |

## Required Fields (cont. 1)

| Field | Type | Required | Description |
| - | - | - | - |
| `disable_root_span_content` | `boolean` | ❌ No | Drop content from the **root span only**, keeping it on child spans (default: `false`). Overridden by `disable_content_logging`, which drops content from every span. See [Controlling Exported Content](#controlling-exported-content) |
| `request_headers` | `string[]` | ❌ No | Request-header name patterns whose values are attached to the root span as `http.request.header.*` attributes. Supports exact names and wildcards (`x-custom-*`, `*`) |

## Environment Variable Substitution

`collector_url`, `metrics_endpoint`, and individual values in `headers`, `trace_headers`, and `metrics_headers` all support the `env.` prefix to read from environment variables at runtime. This keeps sensitive URLs and credentials out of stored configuration.

```json theme={null}
{
  "collector_url": "env.OTEL_COLLECTOR_URL",
  "headers": {
    "Authorization": "env.OTEL_API_KEY",
    "X-Custom-Header": "env.CUSTOM_VALUE"
  }
}
```
