---
title: "Prometheus: Setup"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prometheus: Setup."
relates_to: ["bifrost-features-observability-prometheus", "bifrost-features-observability-prometheus-3"]
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prometheus: Setup.

## Setup

<Tabs group="setup-method">
  <Tab title="UI">
    1. Navigate to **Observability** → **Prometheus** in the Bifrost UI
    2. The `/metrics` endpoint is shown at the top for scraping configuration
    3. To enable Push Gateway:
       * Enter the **Push Gateway URL**
       * Configure **Job Name** and **Push Interval** as needed
       * Optionally set a custom **Instance ID**
       * Enable **Basic Authentication** if required
       * Toggle **Enable Push Gateway** on
       * Click **Save Prometheus Configuration**
  </Tab>

  <Tab title="Config File">
    ```json theme={null}
    {
      "plugins": [
        {
          "name": "telemetry",
          "enabled": true,
          "config": {
            "push_gateway": {
              "enabled": true,
              "push_gateway_url": "http://pushgateway:9091",
              "job_name": "bifrost",
              "push_interval": 15
            }
          }
        }
      ]
    }
    ```

    ### With Basic Auth

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "telemetry",
          "enabled": true,
          "config": {
            "push_gateway": {
              "enabled": true,
              "push_gateway_url": "http://pushgateway:9091",
              "job_name": "bifrost",
              "push_interval": 15,
              "instance_id": "bifrost-node-1",
              "basic_auth": {
                "username": "admin",
                "password": "secret"
              }
            }
          }
        }
      ]
    }
    ```

    ### With Environment Variables

    Use `env.VAR_NAME` to reference environment variables for the Push Gateway URL and credentials:

## Setup (cont. 1)

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "telemetry",
          "enabled": true,
          "config": {
            "push_gateway": {
              "enabled": true,
              "push_gateway_url": "env.PUSHGATEWAY_URL",
              "job_name": "bifrost",
              "push_interval": 15,
              "basic_auth": {
                "username": "env.PUSHGATEWAY_USER",
                "password": "env.PUSHGATEWAY_PASS"
              }
            }
          }
        }
      ]
    }
    ```
  </Tab>
</Tabs>

***

## Available Metrics

The following metrics are available from both the `/metrics` endpoint and Push Gateway:

## HTTP Metrics

| Metric | Type | Description |
| - | - | - |
| `http_requests_total` | Counter | Total HTTP requests by path, method, status |
| `http_request_duration_seconds` | Histogram | HTTP request latency |
| `http_request_size_bytes` | Histogram | Request body size |
| `http_response_size_bytes` | Histogram | Response body size |

<Note>
  The `path` label contains the matched route template (e.g. `/genai/v1beta/models/{model:*}`, `/v1/messages/batches/{batch_id}`), not the raw URL path. This keeps metric cardinality bounded by the number of registered routes instead of growing with every model name or resource ID that appears in a URL. For per-model breakdowns, use the `model` and `provider` labels on the `bifrost_*` metrics.
</Note>
