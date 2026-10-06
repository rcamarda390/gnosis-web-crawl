---
title: "Telemetry: MCP Metrics"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/telemetry.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Telemetry: MCP Metrics."
relates_to: ["bifrost-features-telemetry", "bifrost-features-telemetry-2", "bifrost-features-telemetry-4"]
---

# Telemetry

> Source: https://docs.getbifrost.ai/features/telemetry.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Telemetry: MCP Metrics.

## MCP Metrics

These metrics track MCP (Model Context Protocol) tool calls executed through Bifrost:

| Metric | Type | Description | Labels |
| - | - | - | - |
| `bifrost_mcp_client_operation_duration_seconds` | Histogram | Duration of an MCP tool call, as observed by Bifrost (the MCP client). `_count` gives call volume; a non-empty `error_type` marks failures. | `mcp_client`, `mcp_tool_name`, `mcp_method`, `error_type`, MCP governance labels, custom labels |

MCP Labels:

* `mcp_client`: MCP server label (client name) the tool belongs to
* `mcp_tool_name`: Tool name invoked
* `mcp_method`: MCP method — `tools/call`
* `error_type`: `auth_required` or `_OTHER` on failure; empty on success
* MCP governance labels: `virtual_key_id` / `virtual_key_name`, `team_id` / `team_name`, `customer_id` / `customer_name`, `business_unit_id` / `business_unit_name`

<Note>
  Only tool executions are recorded — lifecycle operations (`ping` / `list_tools`) and codemode tools are skipped. Unlike the LLM metrics, MCP metrics do **not** carry `provider` / `model` or a `network_transport` label.
</Note>

***

## Monitoring Examples

### Success Rate Monitoring

Track the success rate of requests to different providers:

```promql theme={null}
# Success rate by provider
rate(bifrost_success_requests_total[5m]) /
rate(bifrost_upstream_requests_total[5m]) * 100
```

### Token Usage Analysis

Monitor token consumption across different models:

```promql theme={null}
# Input tokens per minute by model
increase(bifrost_input_tokens_total[1m])

# Output tokens per minute by model
increase(bifrost_output_tokens_total[1m])

# Token efficiency (output/input ratio)
rate(bifrost_output_tokens_total[5m]) /
rate(bifrost_input_tokens_total[5m])
```

### Cost Tracking

Monitor spending across providers and models:

```promql theme={null}
# Cost per second by provider
sum by (provider) (rate(bifrost_cost_total[1m]))

# Daily cost estimate
sum by (provider) (increase(bifrost_cost_total[1d]))

# Cost per request by provider and model
sum by (provider, model) (rate(bifrost_cost_total[5m])) /
sum by (provider, model) (rate(bifrost_upstream_requests_total[5m]))
```

### Cache Performance

Track cache effectiveness:

```promql theme={null}
# Cache hit rate by type
rate(bifrost_cache_hits_total[5m]) /
rate(bifrost_upstream_requests_total[5m]) * 100

# Direct vs semantic cache hits
sum by (cache_type) (rate(bifrost_cache_hits_total[5m]))
```

### Error Rate Analysis

Monitor error patterns:

```promql theme={null}
# Error rate by provider
rate(bifrost_error_requests_total[5m]) /
rate(bifrost_upstream_requests_total[5m]) * 100

# Errors by model
sum by (model) (rate(bifrost_error_requests_total[5m]))
```

***

## Configuration

Configure custom Prometheus labels to add dimensions for filtering and analysis:

<Tabs group="config-method">
  <Tab title="Web UI">
    <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-prometheus-labels.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=716407bf4db1dc6b3520c491755ea999" alt="Prometheus Labels" width="3492" height="2358" data-path="media/ui-prometheus-labels.png" />

    1. **Navigate to Configuration**
       * Open Bifrost UI at `http://localhost:8080`
       * Go to **Config** tab

    2. **Prometheus Labels**
       ```
       Custom Labels: team, environment, organization, project
       ```
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    # Update prometheus labels via API
    curl -X PATCH http://localhost:8080/config \
      -H "Content-Type: application/json" \
      -d '{
        "client": {
          "prometheus_labels": ["team", "environment", "organization", "project"]
        }
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "client": {
        "prometheus_labels": ["team", "environment", "organization", "project"],
        "drop_excess_requests": false,
        "initial_pool_size": 300
      }
    }
    ```
  </Tab>
</Tabs>
