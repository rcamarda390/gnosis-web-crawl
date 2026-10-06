---
title: "Provider Configuration: Weighted Load Balancing"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Configuration: Weighted Load Balancing."
relates_to: ["bifrost-quickstart-gateway-provider-configuration", "bifrost-quickstart-gateway-provider-configuration-2", "bifrost-quickstart-gateway-provider-configuration-4"]
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Configuration: Weighted Load Balancing.

## Weighted Load Balancing

Distribute requests across multiple API keys or providers based on custom weights. This example shows how to split traffic 70/30 between two OpenAI keys, useful for managing rate limits or costs across different accounts.

<Tabs group="load-balancing">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/ui-multi-key-for-models.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=a36e2ce332049aaf064910df15b1296a" alt="Weighted Load Balancing Interface" width="3476" height="2232" data-path="media/ui-multi-key-for-models.png" />

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"OpenAI"**
    2. Click **"Add Key"** to add multiple keys
    3. Set weight values (0.7 and 0.3)
    4. Save configuration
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
                "value": "env.OPENAI_API_KEY_1",
                "models": ["*"],
                "weight": 0.7
            },
            {
                "name": "openai-key-2",
                "value": "env.OPENAI_API_KEY_2",
                "models": ["*"],
                "weight": 0.3
            }
        ]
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
              "value": "env.OPENAI_API_KEY_1",
              "models": ["*"],
              "weight": 0.7
            },
            {
              "name": "openai-key-2",
              "value": "env.OPENAI_API_KEY_2",
              "models": ["*"],
              "weight": 0.3
            }
          ]
        }
      }
    }
    ```
  </Tab>
</Tabs>

## Model-Specific Keys

Use different API keys for specific models, allowing you to manage access controls and billing separately. This example uses a premium key for advanced reasoning models (o1-preview, o1-mini) and a standard key for regular GPT models.

<Tabs group="model-keys">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/DI7XIVV33XNLaXJJ/media/ui-multi-key-for-models.png?fit=max&auto=format&n=DI7XIVV33XNLaXJJ&q=85&s=a36e2ce332049aaf064910df15b1296a" alt="Model-Specific Keys Interface" width="3476" height="2232" data-path="media/ui-multi-key-for-models.png" />

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"OpenAI"**
    2. Add first key with models: `["gpt-4o", "gpt-4o-mini"]`
    3. Add premium key with models: `["o1-preview", "o1-mini"]`
    4. Save configuration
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
                "models": ["gpt-4o", "gpt-4o-mini"],
                "weight": 1.0
            },
            {
                "name": "openai-key-2",
                "value": "env.OPENAI_API_KEY_PREMIUM",
                "models": ["o1-preview", "o1-mini"],
                "weight": 1.0
            }
        ]
    }'
    ```
  </Tab>

## Model-Specific Keys (cont. 1)

  <Tab title="Using config.json">
    ```json theme={null}
    {
      "providers": {
        "openai": {
          "keys": [
            {
              "name": "openai-key-1",
              "value": "env.OPENAI_API_KEY",
              "models": ["gpt-4o", "gpt-4o-mini"],
              "weight": 1.0
            },
            {
              "name": "openai-key-2",
              "value": "env.OPENAI_API_KEY_PREMIUM",
              "models": ["o1-preview", "o1-mini"],
              "weight": 1.0
            }
          ]
        }
      }
    }
    ```
  </Tab>
</Tabs>
