---
title: "Retries & Fallbacks: Configuring retries"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks: Configuring retries."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-4.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-6.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks: Configuring retries.

## Configuring retries

Retries are configured per-provider in network_config. The defaults are max_retries: 0 (no retries), retry_backoff_initial: 500 ms, and retry_backoff_max: 5000 ms.

> [tab] Web UI
>
> Retries configuration in the Bifrost Web UI showing Max Retries, Retry Backoff Initial, and Retry Backoff Max fields under Network Config
>
> Navigate to Providers, select a provider, and open the Network Config section.
>
> Set:
>
> * Max Retries - number of additional attempts after the first failure (e.g. 3)
> * Retry Backoff Initial - starting backoff in milliseconds (e.g. 500)
> * Retry Backoff Max - maximum backoff cap in milliseconds (e.g. 5000)

> [tab] API
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/api/providers' \
> --header 'Content-Type: application/json' \
> --data '{
>     "provider": "openai",
>     "keys": [
>         {
>             "name": "openai-key-1",
>             "value": "env.OPENAI_API_KEY",
>             "models": ["*"],
>             "weight": 1.0
>         }
>     ],
>     "network_config": {
>         "max_retries": 3,
>         "retry_backoff_initial": 500,
>         "retry_backoff_max": 5000
>     }
> }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
>     switch provider {
>     case schemas.OpenAI:
>         return &schemas.ProviderConfig{
>             NetworkConfig: schemas.NetworkConfig{
>                 MaxRetries:          3,
>                 RetryBackoffInitial: 500 * time.Millisecond,
>                 RetryBackoffMax:     5 * time.Second,
>             },
>             ConcurrencyAndBufferSize: schemas.DefaultConcurrencyAndBufferSize,
>         }, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
> ```

## Configuring retries (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "openai": {
>       "keys": [
>         { "name": "openai-key-1", "value": "env.OPENAI_KEY_1", "models": ["*"], "weight": 1.0 },
>         { "name": "openai-key-2", "value": "env.OPENAI_KEY_2", "models": ["*"], "weight": 1.0 },
>         { "name": "openai-key-3", "value": "env.OPENAI_KEY_3", "models": ["*"], "weight": 1.0 }
>       ],
>       "network_config": {
>         "max_retries": 3,
>         "retry_backoff_initial": 500,
>         "retry_backoff_max": 5000
>       }
>     }
>   }
> }
> ```
>
> | Field | Type | Default | Description |
> | - | - | - | - |
> | max_retries | integer | 0 | Number of additional attempts after the first failure |
> | retry_backoff_initial | integer (ms) | 500 | Starting backoff duration in milliseconds |
> | retry_backoff_max | integer (ms) | 5000 | Maximum backoff cap in milliseconds |
