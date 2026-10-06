---
title: "Provider Configuration: Custom Concurrency and Buffer Size (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Configuration: Custom Concurrency and Buffer Size (cont. 1)."
relates_to: ["bifrost-quickstart-gateway-provider-configuration", "bifrost-quickstart-gateway-provider-configuration-5", "bifrost-quickstart-gateway-provider-configuration-7"]
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Configuration: Custom Concurrency and Buffer Size (cont. 1).

## Custom Concurrency and Buffer Size (cont. 1)

  <Tab title="Using API">
    ```bash theme={null}
    # OpenAI with high throughput settings
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "openai",
        "keys": [
            {
                "name": "openai-key-1",
                "value": "env.OPENAI_API_KEY",
                "models": ["*"],
                "weight": 1.0
            }
        ],
        "concurrency_and_buffer_size": {
            "concurrency": 100,
            "buffer_size": 500
        }
    }'

    # Anthropic with conservative settings
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "anthropic",
        "keys": [
            {
                "name": "openai-key-1",
                "value": "env.ANTHROPIC_API_KEY",
                "models": ["*"],
                "weight": 1.0
            }
        ],
        "concurrency_and_buffer_size": {
            "concurrency": 25,
            "buffer_size": 100
        }
    }'
    ```
  </Tab>

  <Tab title="Using config.json">
    ```json theme={null}
    {
      "providers": {
        "openai": {
          "keys": [
            {
              "name": "openai-key-1",
              "value": "env.OPENAI_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ],
          "concurrency_and_buffer_size": {
            "concurrency": 100,
            "buffer_size": 500
          }
        },
        "anthropic": {
          "keys": [
            {
              "name": "anthropic-key-1",
              "value": "env.ANTHROPIC_API_KEY",
              "models": ["*"],
              "weight": 1.0
            }
          ],
          "concurrency_and_buffer_size": {
            "concurrency": 25,
            "buffer_size": 100
          }
        }
      }
    }
    ```
  </Tab>
</Tabs>

## Custom Headers

Bifrost supports two ways to add custom headers to provider requests: **static headers** configured at the provider level, and **dynamic headers** passed per-request.

#### Static Headers (Provider Level)

Configure headers that are automatically included in every request to a specific provider. This is useful for provider-specific requirements, API versioning, or organizational metadata.

<Tabs group="static-headers">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/CnHgWKmYLXfJ0GEc/media/ui-extra-headers.png?fit=max&auto=format&n=CnHgWKmYLXfJ0GEc&q=85&s=d29e2ae76e64af57804eb07444ff131a" alt="Extra Headers Configuration Interface" width="3492" height="2358" data-path="media/ui-extra-headers.png" />

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"OpenAI"** → **"Provider level configuration"** → **"Network config"**
    2. Add headers in the **"Extra Headers"** section
    3. Save configuration
  </Tab>

  <Tab title="Using API">
    ```bash theme={null}
    curl --location 'http://localhost:8080/api/providers' \
    --header 'Content-Type: application/json' \
    --data '{
        "provider": "openai",
        "keys": [
            {
                "name": "openai-key-1",
                "value": "env.OPENAI_API_KEY",
                "models": ["*"],
                "weight": 1.0
            }
        ],
        "network_config": {
            "extra_headers": {
                "x-custom-org": "my-organization",
                "x-environment": "production"
            }
        }
    }'
    ```
  </Tab>
