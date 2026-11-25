---
title: "Prometheus: Push-based (Push Gateway)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prometheus: Push-based (Push Gateway)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-prometheus.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-3.md
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prometheus: Push-based (Push Gateway).

## Push-based (Push Gateway)

For multi-node cluster deployments, the Prometheus plugin pushes metrics to a [Prometheus Push Gateway](https://github.com/prometheus/pushgateway). This ensures all nodes' metrics are captured regardless of load balancer routing.

### Configuration

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| push_gateway_url | string \| EnvVar | ✅ Yes | - | Push Gateway URL — supports env.VAR_NAME |
| job_name | string | ❌ No | bifrost | Job label for pushed metrics |
| instance_id | string | ❌ No | hostname | Instance identifier for metric grouping |
| push_interval | integer | ❌ No | 15 | Push interval in seconds (1-300) |
| basic_auth | object | ❌ No | - | Basic auth credentials |

### Basic Auth Configuration

| Field | Type | Required | Description |
| - | - | - | - |
| username | string \| EnvVar | ✅ Yes | Basic auth username — supports env.VAR_NAME |
| password | string \| EnvVar | ✅ Yes | Basic auth password — supports env.VAR_NAME |

## Setup

> [tab] UI
>
> 1. Navigate to Observability → Prometheus in the Bifrost UI
> 2. The /metrics endpoint is shown at the top for scraping configuration
> 3. To enable Push Gateway:
>    * Enter the Push Gateway URL
>    * Configure Job Name and Push Interval as needed
>    * Optionally set a custom Instance ID
>    * Enable Basic Authentication if required
>    * Toggle Enable Push Gateway on
>    * Click Save Prometheus Configuration

> [tab] Config File
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "telemetry",
>       "enabled": true,
>       "config": {
>         "push_gateway": {
>           "enabled": true,
>           "push_gateway_url": "http://pushgateway:9091",
>           "job_name": "bifrost",
>           "push_interval": 15
>         }
>       }
>     }
>   ]
> }
> ```
>
> ### With Basic Auth
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "telemetry",
>       "enabled": true,
>       "config": {
>         "push_gateway": {
>           "enabled": true,
>           "push_gateway_url": "http://pushgateway:9091",
>           "job_name": "bifrost",
>           "push_interval": 15,
>           "instance_id": "bifrost-node-1",
>           "basic_auth": {
>             "username": "admin",
>             "password": "secret"
>           }
>         }
>       }
>     }
>   ]
> }
> ```
>
> ### With Environment Variables
>
> Use env.VAR_NAME to reference environment variables for the Push Gateway URL and credentials:
>
> ```json theme={null}
> {
>   "plugins": [
>     {
>       "name": "telemetry",
>       "enabled": true,
>       "config": {
>         "push_gateway": {
>           "enabled": true,
>           "push_gateway_url": "env.PUSHGATEWAY_URL",
>           "job_name": "bifrost",
>           "push_interval": 15,
>           "basic_auth": {
>             "username": "env.PUSHGATEWAY_USER",
>             "password": "env.PUSHGATEWAY_PASS"
>           }
>         }
>       }
>     }
>   ]
> }
> ```

## Available Metrics

The following metrics are available from both the /metrics endpoint and Push Gateway:

## HTTP Metrics

| Metric | Type | Description |
| - | - | - |
| http_requests_total | Counter | Total HTTP requests by path, method, status |
| http_request_duration_seconds | Histogram | HTTP request latency |
| http_request_size_bytes | Histogram | Request body size |
| http_response_size_bytes | Histogram | Response body size |

> [!NOTE]
>
> The path label contains the matched route template (e.g. /genai/v1beta/models/{model:*}, /v1/messages/batches/{batch_id}), not the raw URL path. This keeps metric cardinality bounded by the number of registered routes instead of growing with every model name or resource ID that appears in a URL. For per-model breakdowns, use the model and provider labels on the bifrost_* metrics.
