---
title: "Datadog: Setup (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/datadog.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Datadog: Setup (cont. 1)."
relates_to: ["bifrost-features-observability-datadog", "bifrost-features-observability-datadog-3", "bifrost-features-observability-datadog-5"]
---

# Datadog

> Source: https://docs.getbifrost.ai/features/observability/datadog.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Datadog: Setup (cont. 1).

## Setup (cont. 1)

    ```go theme={null}
    // Agentless mode configuration
    enableAgentless := true
    ddPlugin, err := datadog.Init(ctx, &datadog.Config{
        ServiceName: "my-llm-service",
        Env:         "production",
        Agentless:   &enableAgentless,
        APIKey:      &schemas.EnvVar{EnvVarName: "DD_API_KEY"},
        Site:        "datadoghq.com",
    }, logger, modelCatalog, "1.0.0")
    ```
  </Tab>

  <Tab title="config.json">
    ### Agent Mode (Minimal)

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "datadog",
          "config": {
            "service_name": "bifrost",
            "env": "production"
          }
        }
      ]
    }
    ```

    ### Agent Mode (Full Configuration)

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "datadog",
          "config": {
            "service_name": "my-llm-gateway",
            "ml_app": "my-ml-application",
            "agent_addr": "localhost:8126",
            "dogstatsd_addr": "localhost:8125",
            "env": "production",
            "version": "1.2.3",
            "custom_tags": {
              "team": "platform",
              "cost_center": "env.COST_CENTER"
            },
            "enable_metrics": true,
            "enable_traces": true,
            "enable_llm_obs": true
          }
        }
      ]
    }
    ```

    ### Agentless Mode

    ```json theme={null}
    {
      "plugins": [
        {
          "enabled": true,
          "name": "datadog",
          "config": {
            "service_name": "my-llm-gateway",
            "env": "production",
            "agentless": true,
            "api_key": "env.DD_API_KEY",
            "site": "datadoghq.com"
          }
        }
      ]
    }
    ```

    Set the environment variable:

    ```bash theme={null}
    export DD_API_KEY="your-datadog-api-key"
    ```
  </Tab>
</Tabs>

***

## Datadog Sites

The plugin supports all Datadog regional sites. Set the `site` field to match your Datadog account region:

| Site | Region | Value |
| - | - | - |
| US1 (default) | United States | `datadoghq.com` |
| US3 | United States | `us3.datadoghq.com` |
| US5 | United States | `us5.datadoghq.com` |
| EU1 | Europe | `datadoghq.eu` |
| AP1 | Asia Pacific (Japan) | `ap1.datadoghq.com` |
| AP2 | Asia Pacific (Australia) | `ap2.datadoghq.com` |
| US1-FED | US Government | `ddog-gov.com` |
| US2-FED | US Government | `us2.ddog-gov.com` |

<Note>
  Ensure your API key corresponds to the selected site. API keys from one region will not work with another.
</Note>

***

## LLM Observability

<Frame>
  <img src="https://mintcdn.com/bifrost/HE3esZlo6PW0-gsx/media/dd-llmobs.png?fit=max&auto=format&n=HE3esZlo6PW0-gsx&q=85&s=293326662ec84536b8fd6f2c35be2db7" alt="Datadog LLM Observability dashboard" width="3504" height="2126" data-path="media/dd-llmobs.png" />
</Frame>

The Datadog plugin integrates with [Datadog LLM Observability](https://docs.datadoghq.com/llm_observability/) to provide AI/ML-specific monitoring capabilities.

## ML App Grouping

LLM traces are grouped under an **ML App** in Datadog. By default, this uses your `service_name`, but you can specify a dedicated ML App name:

```json theme={null}
{
  "service_name": "bifrost-gateway",
  "ml_app": "customer-support-ai"
}
```

This allows you to:

* Group related LLM operations across multiple services
* Track costs and performance by application
* Apply ML-specific alerts and dashboards

## Session Tracking

The plugin supports session tracking via the `x-bf-session-id` header. Include this header in your requests to group related LLM calls into a conversation session:

```bash theme={null}
curl -X POST https://your-bifrost-gateway/v1/chat/completions \
  -H "Authorization: Bearer $API_KEY" \
  -H "x-bf-session-id: user-123-session-456" \
  -d '{...}'
```

Sessions appear in Datadog LLM Observability, allowing you to trace entire conversation flows.
