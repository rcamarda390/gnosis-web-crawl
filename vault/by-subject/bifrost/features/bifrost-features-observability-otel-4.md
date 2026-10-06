---
title: "OpenTelemetry (OTel): Setup (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/otel.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use OpenTelemetry (OTel): Setup (cont. 1)."
relates_to: ["bifrost-features-observability-otel", "bifrost-features-observability-otel-3", "bifrost-features-observability-otel-5"]
---

# OpenTelemetry (OTel)

> Source: https://docs.getbifrost.ai/features/observability/otel.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use OpenTelemetry (OTel): Setup (cont. 1).

## Setup (cont. 1)

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "http://localhost:4318/v1/traces",
            "trace_type": "genai_extension",
            "protocol": "http",
            "headers": {
              "Authorization": "env.OTEL_API_KEY"
            }
          }
        }
      ]
    }
    ```

    If you need to connect to an OTEL collector that requires TLS, configure `tls_ca_cert` and set insecure mode to `false`:

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "otel",
          "config": {
            "service_name": "bifrost",
            "collector_url": "localhost:4317",
            "trace_type": "genai_extension",
            "protocol": "grpc",
            "insecure": false,
            "tls_ca_cert": "/path/to/your/ca.cert",
            "headers": {
              "Authorization": "env.OTEL_API_KEY"
            }
          }
        }
      ]
    }
    ```
  </Tab>

  <Tab title="config.json (v1.5.8+)">
    For Gateway mode, configure via `config.json`:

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
                "collector_url": "http://localhost:4318/v1/traces",
                "trace_type": "genai_extension",
                "protocol": "http",
                "headers": {
                  "Authorization": "env.OTEL_API_KEY"
                }
              }
            ]
          }
        }
      ]
    }
    ```

    If you need to connect to an OTEL collector that requires TLS, configure `tls_ca_cert` and set insecure mode to `false`:

## Setup (cont. 2)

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
                "collector_url": "localhost:4317",
                "trace_type": "genai_extension",
                "protocol": "grpc",
                "insecure": false,
                "tls_ca_cert": "/path/to/your/ca.cert",
                "headers": {
                  "Authorization": "env.OTEL_API_KEY"
                }
              }
            ]
          }
        }
      ]
    }
    ```
  </Tab>
</Tabs>

***

## Quick Start with Docker

Get started quickly with a complete observability stack using the included Docker Compose configuration:
