---
title: "Datadog: Datadog-Side Conversion"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Datadog: Datadog-Side Conversion."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-datadog.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-5.md
  - by-subject/bifrost/features/bifrost-features-observability-datadog-7.md
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Datadog: Datadog-Side Conversion.

## Datadog-Side Conversion

Bifrost sends LLM Observability spans directly. Datadog can also build its own from any
trace carrying GenAI attributes, which would duplicate what Bifrost already sent, so by
default Bifrost marks its traces to opt out.

That opt-out applies to the whole trace, including spans from your own services on it. If
your services instrument their own LLM calls and expect Datadog to convert them, change
this setting:

| Value | Behavior | Use when |
| - | - | - |
| disabled (default) | Bifrost opts the trace out of conversion | Bifrost is your only source of LLM Observability data |
| inherit | Bifrost leaves the decision to the services it shares a trace with | Upstream services already decide per request |
| enabled | Bifrost opts the trace in | You want Datadog to convert every trace Bifrost takes part in |

```json theme={null}
{
  "name": "datadog",
  "config": {
    "agent_addr": "localhost:8126",
    "otel_llmobs_conversion": "inherit"
  }
}
```

> [!WARNING]
>
> Upgrading from a version without this setting? Before it existed, the only way to
> change this behaviour was custom_tags: {"dd_llmobs_enabled": "true"}. That no longer
> works: this setting is applied last and decides the root span, while a custom tag of the
> same name would still land on every other span, leaving one trace carrying both values.
> Bifrost now refuses a config that sets dd_llmobs_enabled through custom_tags, so the
> Datadog plugin does not load until the tag is removed. Move it to this setting before the
> upgrade, not after.

With inherit or enabled, Bifrost keeps sending its own LLM Observability spans and
leaves the GenAI attributes off its APM spans, so Datadog has only your services' spans to
convert and nothing is counted twice. The trade-off is that gen_ai.* is no longer
available for APM span search on Bifrost's spans; the gateway version stays on every span
as bifrost.version.

## Datadog-Side Conversion (cont. 1)

If you would rather Datadog build every LLM Observability span, including Bifrost's, set
enable_llm_obs to false alongside inherit or enabled. Bifrost then stops sending
its own and keeps the GenAI attributes on its APM spans for Datadog to convert. Those
converted spans carry less detail than the ones Bifrost sends directly.

## Gateway Mode

Datadog documents a [pattern for proxy and gateway services](https://docs.datadoghq.com/llm_observability/guide/monitor_proxy_services/)
that makes all traffic through a gateway queryable in one place. Turning it on changes two
things:

* A workflow span is opened for each request, named bifrost.request. Filtering LLM
  Observability on your service plus that name lists gateway requests rather than raw model
  calls, and each request's LLM span sits underneath it.
* MCP tool and task spans are exported, so an agentic request shows the tools it ran
  alongside its model calls.

```json theme={null}
{
  "name": "datadog",
  "config": {
    "agent_addr": "localhost:8126",
    "llmobs_gateway_mode": true
  }
}
```

> [!NOTE]
>
> This changes the shape of exported LLM Observability data: a span is added per request and
> existing LLM spans are nested under it. Saved views, dashboards and breakdowns built on the
> previous shape may need updating, which is why it is off by default. Leaving it off keeps
> exported spans exactly as before.

## What's Captured

For each LLM operation, the plugin sends to LLM Observability:

* Input/Output Messages - Full conversation history with role attribution
* Token Usage - Input, output, and total token counts
* Cost - Calculated cost in USD based on model pricing
* Latency - Request duration and time-to-first-token for streaming
* Model Info - Provider, model name, and request parameters
* Tool Calls - Function/tool call details for agentic workflows
* Tool Results - Results of tool calls, matched to the call they answer
* Tool Definitions - The tool list the request offered the model
* Prompt Tracking - Prompt ID and version when the request used a stored prompt
