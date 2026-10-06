---
title: "OpenTelemetry (OTel): Metrics Push (Cluster Mode)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Metrics Push (Cluster Mode)."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-9", "bifrost-features-observability-otel-11"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Metrics Push (Cluster Mode).

## Metrics Push (Cluster Mode)

<Note>
  **Multi-node deployments**: If you are running multiple Bifrost nodes, use push-based metrics for accurate aggregation. Pull-based `/metrics` scraping may miss nodes behind a load balancer.
</Note>

The OTel plugin supports **push-based metrics export** via OTLP, which is essential for multi-node cluster deployments. Instead of relying on Prometheus scraping each node's `/metrics` endpoint (which can miss nodes behind a load balancer), all nodes actively push metrics to a central OTEL Collector.

MCP client operations are exported as `mcp.client.operation.duration` (histogram, seconds) following the OTel MCP semantic conventions, dimensioned by `mcp.method.name`, `gen_ai.tool.name`, `network.transport`, `error.type`, and the governance dimensions `virtual_key_id`, `virtual_key_name`, `team_id`, `team_name`, `customer_id`, `customer_name`, `business_unit_id`, `business_unit_name`, `project_id`, `project_name`. This histogram covers all MCP client methods (`tools/call`, `tools/list`, `ping`, `initialize`) — to measure tool calls only, filter for `mcp.method.name="tools/call"`.

## Configuration

| Field | Type | Required | Description |
| - | - | - | - |
| `metrics_enabled` | `boolean` | ❌ No | Enable push-based metrics export (default: `false`) |
| `metrics_endpoint` | `string \| EnvVar` | ✅ Yes (if enabled) | OTLP metrics endpoint URL — supports `env.VAR_NAME` |
| `metrics_push_interval` | `integer` | ❌ No | Push interval in seconds (default: `15`, range: 1-300) |
| `metrics_headers` | `object` | ❌ No | Extra headers sent only to the metrics endpoint, overlaid on `headers`. See [Per-signal headers](#per-signal-headers) |
| `overhead_breakdown_enabled` | `boolean` | ❌ No | Export the per-component overhead histogram `bifrost_overhead_component_microseconds`. Requires `metrics_enabled: true` (no metric is exported otherwise). Default `false`. See [Overhead breakdown](#overhead-breakdown) |

<Note>
  The collector is dialed lazily, so an unreachable metrics endpoint never blocks Bifrost startup or request handling. Metrics that fail to push are dropped and retried on the next interval.
</Note>

## Example Configuration

<Tabs group="metrics-config">
  <Tab title="HTTP Protocol">
    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "http://otel-collector:4318/v1/traces",
            "trace_type": "genai_extension",
            "protocol": "http",
            "metrics_enabled": true,
            "metrics_endpoint": "http://otel-collector:4318/v1/metrics",
            "metrics_push_interval": 15
          }
        }
      ]
    }
    ```
  </Tab>

  <Tab title="HTTP Protocol (v1.5+)">
    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "profiles": [
              {
                "service_name": "bifrost",
                "enabled": true,
                "collector_url": "http://otel-collector:4318/v1/traces",
                "trace_type": "genai_extension",
                "protocol": "http",
                "metrics_enabled": true,
                "metrics_endpoint": "http://otel-collector:4318/v1/metrics",
                "metrics_push_interval": 15
              }
            ]
          }
        }
      ]
    }
    ```
  </Tab>

  <Tab title="gRPC Protocol">
    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "otel-collector:4317",
            "trace_type": "genai_extension",
            "protocol": "grpc",
            "metrics_enabled": true,
            "metrics_endpoint": "otel-collector:4317",
            "metrics_push_interval": 15
          }
        }
      ]
    }
    ```
  </Tab>
