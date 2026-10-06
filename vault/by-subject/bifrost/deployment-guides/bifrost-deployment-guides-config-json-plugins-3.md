---
title: "Plugins: Plugin Array Structure (cont. 3)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: Plugin Array Structure (cont. 3)."
relates_to: ["bifrost-deployment-guides-config-json-plugins", "bifrost-deployment-guides-config-json-plugins-2", "bifrost-deployment-guides-config-json-plugins-4"]
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: Plugin Array Structure (cont. 3).

## Plugin Array Structure (cont. 3)

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "otel",
          "enabled": true,
          "config": {
            "collector_url": "http://otel-collector:4318",
            "trace_type": "genai_extension",
            "protocol": "http",
            "service_name": "bifrost-gateway"
          }
        }
      ]
    }
    ```

    **With authentication headers:**

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "otel",
          "enabled": true,
          "config": {
            "collector_url": "https://otel.example.com:4318",
            "trace_type": "open_inference",
            "protocol": "http",
            "service_name": "bifrost",
            "headers": {
              "Authorization": "env.OTEL_AUTH_HEADER"
            }
          }
        }
      ]
    }
    ```

    **With OTLP metrics export:**

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "otel",
          "enabled": true,
          "config": {
            "collector_url": "http://otel-collector:4318",
            "trace_type": "genai_extension",
            "protocol": "http",
            "metrics_enabled": true,
            "metrics_endpoint": "http://otel-collector:4318/v1/metrics",
            "metrics_push_interval": 30
          }
        }
      ]
    }
    ```
  </Tab>

  <Tab title="Maxim">
    ### Maxim Observability

    Sends request traces to the [Maxim](https://www.getmaxim.ai) observability platform.

    | Field | Required | Description |
    | - | - | - |
    | `config.api_key` | Yes | Maxim API key (use `env.` prefix) |
    | `config.log_repo_id` | No | Default Maxim logger repository ID |

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "maxim",
          "enabled": true,
          "config": {
            "api_key": "env.MAXIM_API_KEY",
            "log_repo_id": "your-log-repo-id"
          }
        }
      ]
    }
    ```
  </Tab>

## Plugin Array Structure (cont. 4)

  <Tab title="Datadog">
    ### Datadog

    <Note>
      Datadog is an **enterprise-only** plugin and is silently ignored in OSS builds.
    </Note>

    Sends APM traces and metrics to a Datadog Agent.

    | Field | Default | Description |
    | - | - | - |
    | `config.agent_addr` | `"localhost:8126"` | Datadog Agent address for APM traces |
    | `config.service_name` | `"bifrost"` | Service name in Datadog |
    | `config.env` | - | Environment tag (e.g. `"production"`, `"staging"`) |
    | `config.version` | - | Service version tag |
    | `config.enable_traces` | `true` | Enable APM trace collection |
    | `config.custom_tags` | `{}` | Additional key/value tags for all traces and metrics |

    ```json theme={null}
    {
      "plugins": [
        {
          "name": "datadog",
          "enabled": true,
          "config": {
            "agent_addr": "datadog-agent:8126",
            "service_name": "bifrost",
            "env": "production",
            "enable_traces": true,
            "custom_tags": {
              "team": "platform",
              "region": "us-east-1"
            }
          }
        }
      ]
    }
    ```
  </Tab>
</Tabs>

***
