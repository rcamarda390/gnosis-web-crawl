---
title: "Provider Configuration: Managing Retries"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Configuration: Managing Retries."
relates_to: ["bifrost-quickstart-gateway-provider-configuration", "bifrost-quickstart-gateway-provider-configuration-4", "bifrost-quickstart-gateway-provider-configuration-6"]
---

# Provider Configuration

> Source: https://docs.getbifrost.ai/quickstart/gateway/provider-configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Configuration: Managing Retries.

## Managing Retries

Configure retry behavior for handling temporary failures and rate limits. This example sets up exponential backoff with up to 5 retries, starting with 1ms delay and capping at 10 seconds - ideal for handling transient network issues.

<Info>
  For a full explanation of how retries work, key rotation on rate limits, and
  how retries connect with fallbacks, see [Retries &
  Fallbacks](/features/retries-and-fallbacks).
</Info>

<Tabs group="retry-config">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-concurrency-timeout.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=49801ff84f24b2847b5de83c9afa1d7e" alt="Retry Configuration Interface" width="3492" height="2358" data-path="media/ui-concurrency-timeout.png" />

    1. Navigate to **"Model Providers"** → **"Configurations"** → **"OpenAI"** → **"Provider level configuration"** → **"Network config"**
    2. Set **Max Retries**: `5`
    3. Set **Initial Backoff**: `1` ms
    4. Set **Max Backoff**: `10000` ms
    5. Save configuration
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
            "max_retries": 5,
            "retry_backoff_initial": 1,
            "retry_backoff_max": 10000
        }
    }'
    ```
  </Tab>

## Managing Retries (cont. 1)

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
          "network_config": {
            "max_retries": 5,
            "retry_backoff_initial": 1,
            "retry_backoff_max": 10000
          }
        }
      }
    }
    ```
  </Tab>
</Tabs>

## Custom Concurrency and Buffer Size

Fine-tune performance by adjusting worker concurrency and queue sizes per provider (defaults are 1000 workers and 5000 queue size). This example gives OpenAI higher limits (100 workers, 500 queue) for high throughput, while Anthropic gets conservative limits to respect their rate limits.

<Tabs group="concurrency-config">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-concurrency-buffer-size.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=2c56cb51da2fc0ed83584ccb833b34d6" alt="Concurrency Configuration Interface" width="3492" height="2358" data-path="media/ui-concurrency-buffer-size.png" />

    1. Navigate to **"Model Providers"** → **"Configurations"** → **{Provider}** → **"Provider level configuration"** → **"Performance tuning"**
    2. Set **Concurrency**: Worker count (100 for OpenAI, 25 for Anthropic)
    3. Set **Buffer Size**: Queue size (500 for OpenAI, 100 for Anthropic)
    4. Save configuration
  </Tab>
