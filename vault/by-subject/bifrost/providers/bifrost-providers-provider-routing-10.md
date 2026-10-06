---
title: "Provider Routing: How It Works"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Provider Routing: How It Works."
relates_to: ["bifrost-providers-provider-routing", "bifrost-providers-provider-routing-9", "bifrost-providers-provider-routing-11"]
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Provider Routing: How It Works.

## How It Works

When a Virtual Key has `provider_configs` defined:

1. **Request arrives** with a Virtual Key (e.g., `x-bf-vk: vk-prod-main`)
2. **Model validation**: Bifrost checks if the requested model is allowed for any configured provider
3. **Provider filtering**: Providers are filtered based on:
   * Model availability in `allowed_models`
   * Budget limits (current usage vs max limit)
   * Rate limits (tokens/requests per time window)
4. **Weighted selection**: A provider is selected using weighted random distribution
5. **Provider prefix added**: Model string becomes `provider/model` (e.g., `openai/gpt-4o`)
6. **Fallbacks created**: Remaining providers sorted by weight (descending) are added as fallbacks

## Configuration Example

```json theme={null}
{
  "provider_configs": [
    {
      "provider": "openai",
      "allowed_models": ["gpt-4o", "gpt-4o-mini"],
      "key_ids": ["*"],
      "weight": 0.3,
      "budgets": [
        {
          "max_limit": 100.0,
          "reset_duration": "1M"
        }
      ]
    },
    {
      "provider": "azure",
      "allowed_models": ["gpt-4o"],
      "key_ids": ["*"],
      "weight": 0.7,
      "rate_limit": {
        "token_max_limit": 100000,
        "token_reset_duration": "1m"
      }
    }
  ]
}
```

## Request Flow

<Steps>
  <Step title="Request with Virtual Key">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "x-bf-vk: vk-prod-main" \
      -d '{"model": "gpt-4o", "messages": [...]}'
    ```
  </Step>

  <Step title="Governance Evaluation">
    * OpenAI: ✅ Has `gpt-4o` in allowed\_models, budget OK, weight 0.3
    * Azure: ✅ Has `gpt-4o` in allowed\_models, rate limit OK, weight 0.7
  </Step>

  <Step title="Weighted Selection">
    * 70% chance → Azure
    * 30% chance → OpenAI
  </Step>

  <Step title="Request Transformation">
    ```json theme={null}
    {
      "model": "azure/gpt-4o",
      "messages": [...],
      "fallbacks": ["openai/gpt-4o"]
    }
    ```
  </Step>
</Steps>

## Key Features

| Feature | Description |
| - | - |
| **Explicit Control** | Define exactly which providers and models are accessible |
| **Budget Enforcement** | Automatically exclude providers exceeding budget limits |
| **Rate Limit Protection** | Skip providers that have hit rate limits |
| **Weighted Distribution** | Control traffic distribution with custom weights |
| **Automatic Fallbacks** | Failed providers automatically retry with next highest weight |
