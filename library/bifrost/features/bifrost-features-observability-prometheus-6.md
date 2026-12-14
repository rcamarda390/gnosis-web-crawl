---
title: "Prometheus: Overhead Breakdown"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Prometheus: Overhead Breakdown."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-prometheus.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-5.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-7.md
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Prometheus: Overhead Breakdown.

## Overhead Breakdown

bifrost_overhead_component_microseconds decomposes the same overhead measured by bifrost_overhead_latency_microseconds into per-component histograms. It carries the same base labels as bifrost_overhead_latency_microseconds (see Default Labels) plus an overhead_component label naming the internal component, and shares the same bucket boundaries. Summing every component for a given label set reconstructs the scalar total.

overhead_component takes one of a fixed set of ten values. Each rolls the individual pipeline spans up into a category, matching the categories the Bifrost UI's [log-detail overhead breakdown](by-subject/bifrost/features/bifrost-features-observability-latency-breakdown.md) groups into, so the metric and the UI agree:

## Overhead Breakdown (cont. 1)

| Value | UI label | Component |
| - | - | - |
| serialization | Serialization | JSON parsing and encoding at the request edges (request/response unmarshal and marshal) |
| conversion | Conversion | Translating between Bifrost's unified schema and the provider's native shape, including per-chunk stream conversion |
| plugins | Plugins | All plugin hook spans combined, across every configured plugin |
| middleware | Middleware | HTTP transport auth and access-control middleware |
| routing | Key selection | Selecting which provider API key to use (key-pool lookup and key selection) |
| processing | Processing | Internal pipeline glue: request setup, pre/post-hook loops, worker setup and handoff, queue wait, and attribute population |
| networking | Networking | Handling between client, gateway, and provider: provider-side processing, request context, response headers, response finalize, request signing, and credential fetch |
| streaming | Client delivery | Streaming egress: backpressure and writing chunks back to the client |
| miscellaneous | Miscellaneous | Small glue work not worth its own span, plus the residual overhead not attributed to any phase span |
| other | Other | Any unmapped bucket (its presence signals a new bucket needs a category) |

The set is bounded, so the list above is exhaustive.

This metric is off by default. Enable it with the telemetry plugin's overhead_breakdown_enabled config field (a sibling of metrics_enabled), or toggle Enable Overhead Breakdown on the pull-based tab of the Observability → Prometheus page in the UI.

```json theme={null}
{
  "plugins": [
    {
      "name": "telemetry",
      "enabled": true,
      "config": {
        "overhead_breakdown_enabled": true
      }
    }
  ]
}
```

## Overhead Breakdown (cont. 2)

> [!NOTE]
>
> The breakdown is computed from completed trace spans, so it only populates when tracing/observability is active for the request. With tracing off, bifrost_overhead_component_microseconds stays empty even when overhead_breakdown_enabled is on.

## Bifrost MCP Metrics

Emitted for MCP (Model Context Protocol) tool calls executed through Bifrost:

| Metric | Type | Description |
| - | - | - |
| bifrost_mcp_client_operation_duration_seconds | Histogram | Duration of an MCP tool call, observed by Bifrost (the MCP client). _count is call volume; a non-empty error_type marks failures. |

Labels: mcp_client (server label), mcp_tool_name, mcp_method (tools/call), error_type (auth_required / _OTHER on failure, empty on success), plus the governance labels virtual_key_id/virtual_key_name, team_id/team_name, customer_id/customer_name, business_unit_id/business_unit_name, project_id/project_name, and any custom labels. Only tool executions are recorded (lifecycle ping/list_tools and codemode tools are skipped); provider/model and network_transport are not labels here.
