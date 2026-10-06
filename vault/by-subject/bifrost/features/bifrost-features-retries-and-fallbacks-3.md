---
title: "Retries & Fallbacks: Configuring retries"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Retries & Fallbacks: Configuring retries."
relates_to: ["bifrost-features-retries-and-fallbacks", "bifrost-features-retries-and-fallbacks-2", "bifrost-features-retries-and-fallbacks-4"]
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Retries & Fallbacks: Configuring retries.

## Configuring retries

Retries are configured per-provider in `network_config`. The defaults are `max_retries: 0` (no retries), `retry_backoff_initial: 500` ms, and `retry_backoff_max: 5000` ms.

<Tabs group="config-method">
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/yMrf9PoN6zx_eXsX/media/ui-retries-network-config.png?fit=max&auto=format&n=yMrf9PoN6zx_eXsX&q=85&s=c639e7414b50543f4daa5c0b1179e03a" alt="Retries configuration in the Bifrost Web UI showing Max Retries, Retry Backoff Initial, and Retry Backoff Max fields under Network Config" width="3492" height="2366" data-path="media/ui-retries-network-config.png" />
    </Frame>

    Navigate to **Providers**, select a provider, and open the **Network Config** section.

    Set:

    * **Max Retries** - number of additional attempts after the first failure (e.g. `3`)
    * **Retry Backoff Initial** - starting backoff in milliseconds (e.g. `500`)
    * **Retry Backoff Max** - maximum backoff cap in milliseconds (e.g. `5000`)
  </Tab>

  <Tab title="API">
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
            "max_retries": 3,
            "retry_backoff_initial": 500,
            "retry_backoff_max": 5000
        }
    }'
    ```
  </Tab>

## Configuring retries (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
        switch provider {
        case schemas.OpenAI:
            return &schemas.ProviderConfig{
                NetworkConfig: schemas.NetworkConfig{
                    MaxRetries:          3,
                    RetryBackoffInitial: 500 * time.Millisecond,
                    RetryBackoffMax:     5 * time.Second,
                },
                ConcurrencyAndBufferSize: schemas.DefaultConcurrencyAndBufferSize,
            }, nil
        }
        return nil, fmt.Errorf("provider %s not supported", provider)
    }
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "openai": {
          "keys": [
            { "name": "openai-key-1", "value": "env.OPENAI_KEY_1", "models": ["*"], "weight": 1.0 },
            { "name": "openai-key-2", "value": "env.OPENAI_KEY_2", "models": ["*"], "weight": 1.0 },
            { "name": "openai-key-3", "value": "env.OPENAI_KEY_3", "models": ["*"], "weight": 1.0 }
          ],
          "network_config": {
            "max_retries": 3,
            "retry_backoff_initial": 500,
            "retry_backoff_max": 5000
          }
        }
      }
    }
    ```

    | Field | Type | Default | Description |
    | - | - | - | - |
    | `max_retries` | integer | `0` | Number of additional attempts after the first failure |
    | `retry_backoff_initial` | integer (ms) | `500` | Starting backoff duration in milliseconds |
    | `retry_backoff_max` | integer (ms) | `5000` | Maximum backoff cap in milliseconds |
  </Tab>
</Tabs>
