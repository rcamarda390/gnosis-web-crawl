---
title: "OpenTelemetry (OTel): Quick Start with Docker (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Quick Start with Docker (cont. 2)."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-5", "bifrost-features-observability-otel-7"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Quick Start with Docker (cont. 2).

## Quick Start with Docker (cont. 2)

This launches:

* **OTel Collector** - Receives traces on ports 4317 (gRPC) and 4318 (HTTP)
* **Tempo** - Distributed tracing backend
* **Prometheus** - Metrics collection
* **Grafana** - Visualization dashboard

Access Grafana at `http://localhost:3000` (default credentials: admin/admin)

<Frame>
  <img src="https://mintcdn.com/bifrost/HE3esZlo6PW0-gsx/media/grafana-otel-traces.png?fit=max&auto=format&n=HE3esZlo6PW0-gsx&q=85&s=59f4d1f541a4ff90c8c3a9949de316a4" alt="Okta Applications page" width="2196" height="1214" data-path="media/grafana-otel-traces.png" />
</Frame>

***

## Popular Platform Integrations

<Tabs group="platforms">
  <Tab title="Grafana Cloud">
    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "https://otlp-gateway-prod-us-central-0.grafana.net/otlp",
            "trace_type": "genai_extension",
            "protocol": "http",
            "headers": {
              "Authorization": "env.GRAFANA_CLOUD_API_KEY"
            }
          }
        }
      ]
    }
    ```

    Set environment variable:

    ```bash theme={null}
    export GRAFANA_CLOUD_API_KEY="Basic <your-base64-encoded-token>"
    ```
  </Tab>

  <Tab title="Datadog">
    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "https://trace.agent.datadoghq.com",
            "trace_type": "genai_extension",
            "protocol": "http",
            "headers": {
              "DD-API-KEY": "env.DATADOG_API_KEY"
            }
          }
        }
      ]
    }
    ```

    Set environment variable:

    ```bash theme={null}
    export DATADOG_API_KEY="your-datadog-api-key"
    ```
  </Tab>

  <Tab title="New Relic">
    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "https://otlp.nr-data.net:4318",
            "trace_type": "genai_extension",
            "protocol": "http",
            "headers": {
              "api-key": "env.NEW_RELIC_LICENSE_KEY"
            }
          }
        }
      ]
    }
    ```

    Set environment variable:

    ```bash theme={null}
    export NEW_RELIC_LICENSE_KEY="your-license-key"
    ```
  </Tab>
