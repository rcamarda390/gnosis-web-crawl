---
title: "OpenTelemetry (OTel): Environment Variable Substitution"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenTelemetry (OTel): Environment Variable Substitution."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-otel.md
  - by-subject/bifrost/features/bifrost-features-observability-otel-3.md
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenTelemetry (OTel): Environment Variable Substitution.

## Environment Variable Substitution

collector_url, metrics_endpoint, and individual values in headers, trace_headers, and metrics_headers all support the env. prefix to read from environment variables at runtime. This keeps sensitive URLs and credentials out of stored configuration.

```json theme={null}
{
  "collector_url": "env.OTEL_COLLECTOR_URL",
  "headers": {
    "Authorization": "env.OTEL_API_KEY",
    "X-Custom-Header": "env.CUSTOM_VALUE"
  }
}
```

## Per-signal headers

> [!NOTE]
>
> trace_headers and metrics_headers are available in Bifrost v2.0.0 and above.

headers are sent to both the trace and metrics endpoints. When a collector needs a header on only one signal — for example a Databricks table name required on the metrics endpoint — use trace_headers or metrics_headers. Each is overlaid on top of headers for its own endpoint, and on a key collision the per-signal value wins.

```json theme={null}
{
  "collector_url": "https://collector.example.com/v1/traces",
  "protocol": "http",
  "trace_type": "genai_extension",
  "headers": {
    "Authorization": "env.OTEL_API_KEY"
  },
  "metrics_enabled": true,
  "metrics_endpoint": "https://collector.example.com/v1/metrics",
  "metrics_headers": {
    "x-databricks-zerobus-table-name": "my_catalog.my_schema.my_metrics_table"
  }
}
```

In this example the trace endpoint receives only Authorization, while the metrics endpoint receives both Authorization and x-databricks-zerobus-table-name. See the Databricks integration below for a full example.

## Resource Attributes

The plugin supports the standard OTEL_RESOURCE_ATTRIBUTES environment variable. Any attributes defined in this variable will be automatically attached to every span emitted by the plugin.

```bash theme={null}
export OTEL_RESOURCE_ATTRIBUTES="deployment.environment=production,service.version=1.2.3,team.name=platform"
```

These attributes appear as resource-level metadata on all traces:

```json theme={null}
{
  "resource": {
    "attributes": {
      "service.name": "bifrost",
      "deployment.environment": "production",
      "service.version": "1.2.3",
      "team.name": "platform"
    }
  }
}
```

This is useful for:

* Environment identification - Distinguish between production, staging, and development traces
* Service versioning - Track which version of your service generated the trace
* Team attribution - Tag traces with team ownership for filtering and alerting
* Custom metadata - Add any key-value pairs relevant to your observability needs

## Session Tracking

Whenever a request carries the [x-bf-session-id](by-subject/bifrost/providers/bifrost-providers-request-options.md) header, Bifrost tags the trace's root span with the OTEL-conventional session.id attribute. This happens regardless of the group_traces_by_session setting, so you can always filter and correlate traces by session in your backend even when each request remains its own trace.
