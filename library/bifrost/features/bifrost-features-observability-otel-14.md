---
title: "OpenTelemetry (OTel): Automatic Span Management"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use OpenTelemetry (OTel): Automatic Span Management."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-13.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-15.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use OpenTelemetry (OTel): Automatic Span Management.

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

## Environment Variable Security

Sensitive URLs and credentials never need to appear in stored configuration. The collector_url, metrics_endpoint, and header values all accept the env.VAR_NAME format:

```json theme={null}
{
  "collector_url": "env.OTEL_COLLECTOR_URL",
  "metrics_endpoint": "env.OTEL_METRICS_ENDPOINT",
  "headers": {
    "Authorization": "env.OTEL_API_KEY"
  }
}
```

The plugin resolves each env.VAR_NAME reference from the process environment at runtime. Stored configuration (database or config file) retains the env.VAR_NAME string — the resolved value is never persisted. API responses return EnvVar objects with sensitive resolved values redacted.

## Filtering Plugin Spans

By default every plugin's pre- and post-hook execution generates a span, which can bloat traces when many plugins are active (e.g. 8 built-in plugins × 2 hooks = 16 plugin spans per request). Use plugin_span_filter inside the OTEL plugin config to control which plugin spans are exported.

Via config.json (inside the OTEL plugin config):

```json theme={null}
{
  "plugins": [
    {
      "name": "otel",
      "enabled": true,
      "config": {
        "collector_url": "...",
        "trace_type": "genai_extension",
        "protocol": "http",
        "plugin_span_filter": {
          "mode": "exclude",
          "plugins": ["logging", "compat", "telemetry", "otel"]
        }
      }
    }
  ]
}
```

Via the UI: Open the Observability page, select the Open Telemetry connector, and click Configure Plugin Tracing. Toggle individual plugins on or off and save. UI-saved settings persist across restarts unless source_of_truth: "config.json" makes the file authoritative.

Filter modes:

| Mode | Behaviour |
| - | - |
| exclude | Export spans for all plugins except those listed |
| include | Export spans only for the listed plugins |

Plugin names: list each plugin using the exact name shown for it in the Configure Plugin Tracing sheet — this is the same name that appears in the span (plugin.<name>.<stage>), and it is what the filter matches against. The built-in OSS plugins are telemetry, prompts, logging, governance, otel, semantic_cache, compat, and maxim. In enterprise deployments some plugins are registered under a different name than their config key — for example the prompts and governance plugins appear as enterprise-prompts and enterprise-governance — so always copy the name from the tracing sheet rather than assuming the config key.

When a plugin span is filtered out, its children are automatically re-parented to the nearest exported ancestor so the trace hierarchy stays connected.

## Filtering Plugin Spans (cont. 1)

> [!NOTE]
>
> plugin_span_filter follows the standard plugin config precedence rules. To make a config.json value override UI-saved DB settings on restart, set source_of_truth: "config.json". See [Source of Truth & Reconciliation](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md) for details.
