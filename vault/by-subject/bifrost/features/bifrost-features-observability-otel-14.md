---
title: "OpenTelemetry (OTel): Filtering Plugin Spans"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Filtering Plugin Spans."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-13"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Filtering Plugin Spans.

## Filtering Plugin Spans

By default every plugin's pre- and post-hook execution generates a span, which can bloat traces when many plugins are active (e.g. 8 built-in plugins × 2 hooks = 16 plugin spans per request). Use `plugin_span_filter` inside the OTEL plugin config to control which plugin spans are exported.

**Via config.json** (inside the OTEL plugin config):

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

**Via the UI**: Open the **Observability** page, select the **Open Telemetry** connector, and click **Configure Plugin Tracing**. Toggle individual plugins on or off and save. UI-saved settings persist across restarts unless `source_of_truth: "config.json"` makes the file authoritative.

**Filter modes:**

| Mode | Behaviour |
| - | - |
| `exclude` | Export spans for all plugins **except** those listed |
| `include` | Export spans **only** for the listed plugins |

**Plugin names:** list each plugin using the exact name shown for it in the **Configure Plugin Tracing** sheet — this is the same name that appears in the span (`plugin.<name>.<stage>`), and it is what the filter matches against. The built-in OSS plugins are `telemetry`, `prompts`, `logging`, `governance`, `otel`, `semantic_cache`, `compat`, and `maxim`. In enterprise deployments some plugins are registered under a different name than their config key — for example the prompts and governance plugins appear as `enterprise-prompts` and `enterprise-governance` — so always copy the name from the tracing sheet rather than assuming the config key.

When a plugin span is filtered out, its children are automatically re-parented to the nearest exported ancestor so the trace hierarchy stays connected.

## Filtering Plugin Spans (cont. 1)

<Note>
  `plugin_span_filter` follows the standard plugin config precedence rules. To make a config.json value override UI-saved DB settings on restart, set `source_of_truth: "config.json"`. See [Source of Truth & Reconciliation](/deployment-guides/config-json/source-of-truth) for details.
</Note>

***

## When to Use

### OTel Plugin

Choose the OTel plugin when you:

* Have existing OpenTelemetry infrastructure
* Need to correlate LLM traces with application traces
* Require compliance with enterprise observability standards
* Want vendor flexibility (switch backends without code changes)
* Need multi-service distributed tracing

### vs. Built-in Observability

Use [Built-in Observability](./default) for:

* Local development and testing
* Simple self-hosted deployments
* No external dependencies
* Direct database access to logs

### vs. Maxim Plugin

Use the [Maxim Plugin](./maxim) for:

* Advanced LLM evaluation and testing
* Prompt engineering and experimentation
* Team collaboration and governance
* Production monitoring with alerts
* Dataset management and curation

***

## Troubleshooting

### Connection Issues

Verify collector is reachable:

```bash theme={null}
# Test HTTP endpoint
curl -v http://localhost:4318/v1/traces

# Test gRPC endpoint (requires grpcurl)
grpcurl -plaintext localhost:4317 list
```

### Missing Traces

Check Bifrost logs for emission errors:

```bash theme={null}
# Enable debug logging
bifrost-http --log-level debug
```

### Authentication Failures

Verify environment variables are set:

```bash theme={null}
echo $OTEL_API_KEY
```

***

## Next Steps

* **[Built-in Observability](./default)** - Local logging for development
* **[Maxim Plugin](./maxim)** - Advanced LLM evaluation and monitoring
* **[Telemetry](../telemetry)** - Prometheus metrics and dashboards

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
