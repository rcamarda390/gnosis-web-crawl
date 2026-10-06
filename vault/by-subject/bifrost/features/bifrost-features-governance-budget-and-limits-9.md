---
title: "Budget and Limits: Configuration Guide (cont. 7)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Budget and Limits: Configuration Guide (cont. 7)."
relates_to: ["bifrost-features-governance-budget-and-limits", "bifrost-features-governance-budget-and-limits-8", "bifrost-features-governance-budget-and-limits-10"]
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Budget and Limits: Configuration Guide (cont. 7).

## Configuration Guide (cont. 7)

    ```json theme={null}
    {
      "governance": {
        "virtual_keys": [
          {
            "id": "vk-prod-hv",
            "name": "production-high-volume-vk",
            "provider_configs": [
              {"id": 20, "provider": "openai",       "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.5, "rate_limit_id": "rl-openai"},
              {"id": 21, "provider": "anthropic",    "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.3, "rate_limit_id": "rl-anthropic"},
              {"id": 22, "provider": "azure-openai", "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.2, "rate_limit_id": "rl-azure"}
            ]
          }
        ],
        "budgets": [
          {"id": "b-openai",    "provider_config_id": 20, "max_limit": 5000.00, "reset_duration": "1M"},
          {"id": "b-anthropic", "provider_config_id": 21, "max_limit": 3000.00, "reset_duration": "1M"},
          {"id": "b-azure",     "provider_config_id": 22, "max_limit": 2000.00, "reset_duration": "1M"}
        ],
        "rate_limits": [
          {"id": "rl-openai",    "token_max_limit": 10000000, "token_reset_duration": "1h", "request_max_limit": 10000, "request_reset_duration": "1h"},
          {"id": "rl-anthropic", "token_max_limit": 6000000,  "token_reset_duration": "1h", "request_max_limit": 6000,  "request_reset_duration": "1h"},
          {"id": "rl-azure",     "token_max_limit": 4000000,  "token_reset_duration": "1h", "request_max_limit": 4000,  "request_reset_duration": "1h"}
        ]
      }
    }
    ```

    **Validation Rules:**

    * Budget limits must be positive numbers
    * Reset durations must be valid time formats
    * Rate limits must be positive integers
    * Provider names must match configured providers
  </Tab>
</Tabs>

## Example 1: Mixed Provider Budgets

A virtual key configured with multiple providers and different budget allocations:

```json theme={null}
{
  "governance": {
    "virtual_keys": [
      {
        "id": "vk-mkt",
        "name": "marketing-team-vk",
        "provider_configs": [
          {"id": 30, "provider": "openai",    "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.7},
          {"id": 31, "provider": "anthropic", "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.3}
        ]
      }
    ],
    "budgets": [
      {"id": "b-vk-mkt", "virtual_key_id": "vk-mkt",      "max_limit": 100, "reset_duration": "1M"},
      {"id": "b-openai", "provider_config_id": 30,        "max_limit": 50,  "reset_duration": "1M"},
      {"id": "b-anth",   "provider_config_id": 31,        "max_limit": 30,  "reset_duration": "1M"}
    ]
  }
}
```

**Behavior:**

* OpenAI requests limited to 50 dollars/month at provider level + 100 dollars/month at VK level
* Anthropic requests limited to 30 dollars/month at provider level + 100 dollars/month at VK level
* If any provider's budget is exhausted, all requests to that provider will be blocked

## Example 2: Provider-Specific Rate Limits

Different rate limits based on provider capabilities:

```json theme={null}
{
  "governance": {
    "virtual_keys": [
      {
        "id": "vk-hv",
        "name": "high-volume-vk",
        "provider_configs": [
          {"id": 40, "provider": "openai",    "allowed_models": ["*"], "key_ids": ["*"], "rate_limit_id": "rl-openai"},
          {"id": 41, "provider": "anthropic", "allowed_models": ["*"], "key_ids": ["*"], "rate_limit_id": "rl-anthropic"}
        ]
      }
    ],
    "rate_limits": [
      {"id": "rl-openai",    "request_max_limit": 1000, "request_reset_duration": "1h", "token_max_limit": 1000000, "token_reset_duration": "1h"},
      {"id": "rl-anthropic", "request_max_limit": 500,  "request_reset_duration": "1h", "token_max_limit": 500000,  "token_reset_duration": "1h"}
    ]
  }
}
```

**Behavior:**

* OpenAI: 1000 requests/hour, 1M tokens/hour
* Anthropic: 500 requests/hour, 500K tokens/hour
* If any provider's rate limits are exceeded, all requests to that provider will be blocked
