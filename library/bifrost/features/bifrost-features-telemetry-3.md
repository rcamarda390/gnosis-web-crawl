---
title: "Telemetry: Upstream Provider Metrics (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/telemetry.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Telemetry: Upstream Provider Metrics (cont. 3)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-telemetry.md
  - by-subject/bifrost/features/bifrost-features-telemetry-2.md
  - by-subject/bifrost/features/bifrost-features-telemetry-4.md
---

# Telemetry

> Source: https://docs.getbifrost.ai/features/telemetry.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Telemetry: Upstream Provider Metrics (cont. 3).

## Upstream Provider Metrics (cont. 3)

user_id / user_name are not Base Labels. They are opt-in via the telemetry plugin's user_labels_enabled config field, because user identity has unbounded cardinality and multiplies series count. See [Prometheus → User Labels](by-subject/bifrost/features/bifrost-features-observability-prometheus.md).

> [!NOTE]
>
> bifrost_overhead_component_microseconds is off by default. Enable it with the telemetry plugin's overhead_breakdown_enabled config field (a sibling of metrics_enabled). It carries the Base Labels above plus an overhead_component label whose value is one of ten fixed categories (serialization, conversion, plugins, middleware, routing, processing, networking, streaming, miscellaneous, other), the same categories the Bifrost UI's log-detail overhead breakdown groups into; summing the components for a given label set reconstructs bifrost_overhead_latency_microseconds. Because the breakdown is derived from completed trace spans, it only populates when tracing is active for the request. See [Prometheus → Overhead Breakdown](by-subject/bifrost/features/bifrost-features-observability-prometheus.md).

## Streaming Metrics

These metrics capture latency characteristics specific to streaming responses:

| Metric | Type | Description | Labels |
| - | - | - | - |
| bifrost_stream_first_token_latency_seconds | Histogram | Time from request start to first streamed token | Base Labels |
| bifrost_stream_inter_token_latency_seconds | Histogram | Latency between subsequent streamed tokens | Base Labels |

## MCP Metrics

These metrics track MCP (Model Context Protocol) tool calls executed through Bifrost:

| Metric | Type | Description | Labels |
| - | - | - | - |
| bifrost_mcp_client_operation_duration_seconds | Histogram | Duration of an MCP tool call, as observed by Bifrost (the MCP client). _count gives call volume; a non-empty error_type marks failures. | mcp_client, mcp_tool_name, mcp_method, error_type, MCP governance labels, custom labels |

MCP Labels:

* mcp_client: MCP server label (client name) the tool belongs to
* mcp_tool_name: Tool name invoked
* mcp_method: MCP method — tools/call
* error_type: auth_required or _OTHER on failure; empty on success
* MCP governance labels: virtual_key_id / virtual_key_name, team_id / team_name, customer_id / customer_name, business_unit_id / business_unit_name

> [!NOTE]
>
> Only tool executions are recorded — lifecycle operations (ping / list_tools) and codemode tools are skipped. Unlike the LLM metrics, MCP metrics do not carry provider / model or a network_transport label.
