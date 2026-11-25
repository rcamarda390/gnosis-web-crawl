---
title: "Datadog: Controlling Exported Content"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Controlling Exported Content."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-9.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-11.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Controlling Exported Content.

## Controlling Exported Content

Set disable_content_logging: true to stop message content from reaching Datadog. Input and output messages, prompt and instructions, embedding inputs, model reasoning, tool definitions, calls, and results, and the stored-prompt identifiers used for prompt tracking are dropped from both APM spans and LLM Observability payloads. Metadata is still exported, including model, provider, tokens, cost, latency, status, and governance attribution, so metrics and dashboards are unaffected.

```json theme={null}
{
  "name": "datadog",
  "config": {
    "agent_addr": "localhost:8126",
    "disable_content_logging": true
  }
}
```

> [!WARNING]
>
> This flag is independent of the global client.disable_content_logging, which governs the Bifrost log store only. Setting the client flag does not stop content from reaching Datadog. Set disable_content_logging on the Datadog connector as well.
>
> It also does not cover attribution identifiers. Metric tags continue to include user_id, user_name, team_ids, team_names, customer_ids, customer_names, business_unit_ids, business_unit_names, project_id, and project_name. If end-user identifiers are sensitive in your deployment, treat that as a separate concern from content logging.
>
> Values captured via request_headers are attached to spans regardless of this flag. Only enable header capture for headers you intend to export.

## Performance Metrics

* Token usage (prompt, completion, total)
* Cost calculations in USD
* Latency and timing (start/end timestamps)
* Time to first token (streaming)
* Error details with status codes

## Bifrost Context

* Virtual key ID and name
* Selected key ID and name
* Team ID and name
* Customer ID and name
* Complexity tier and mechanism (only when a routing rule references complexity_tier)
* Retry count and fallback index

## Excluding Attributes

Some span attributes are large and not needed downstream. Tool definitions are a common example. List the attribute names you want left out of exported spans:

```json theme={null}
{
  "excluded_attributes": ["gen_ai.request.tools"]
}
```

Names are matched exactly, as they appear on the exported span. A name that does not match any attribute is ignored, so a typo silently has no effect. Check the spelling against a span you have already received.

This is different from Plugin Span Filtering, which chooses which plugin spans to export. Use excluded_attributes to drop individual attributes from the spans you do export.

## Plugin Span Filtering

By default every plugin's pre- and post-hook execution generates a span, which can bloat APM traces when many plugins are active (e.g. 8 built-in plugins × 2 hooks = 16 plugin spans per request). Use plugin_span_filter inside the Datadog plugin config to control which plugin spans are exported. It selects whole spans by plugin name, not individual attributes. To drop an attribute, see Excluding Attributes. This affects only the exported APM trace spans; plugin execution and metrics are unchanged.

Via config.json (inside the Datadog plugin config):

```json theme={null}
{
  "plugins": [
    {
      "name": "datadog",
      "enabled": true,
      "config": {
        "service_name": "bifrost",
        "agent_addr": "localhost:8126",
        "enable_traces": true,
        "plugin_span_filter": {
          "mode": "exclude",
          "plugins": ["logging", "compat", "telemetry"]
        }
      }
    }
  ]
}
```

Via the UI: Open the Observability page, select the Datadog connector, and click Configure Plugin Tracing. Toggle individual plugins on or off and save. UI-saved settings persist across restarts unless source_of_truth: "config.json" makes the file authoritative.

Filter modes:

| Mode | Behaviour |
| - | - |
| exclude | Export spans for all plugins except those listed |
| include | Export spans only for the listed plugins |
