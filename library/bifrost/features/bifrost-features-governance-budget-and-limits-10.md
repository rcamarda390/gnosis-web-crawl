---
title: "Budget and Limits: Example 1: Mixed Provider Budgets"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits: Example 1: Mixed Provider Budgets."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-9.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-11.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits: Example 1: Mixed Provider Budgets.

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

Behavior:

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

Behavior:

* OpenAI: 1000 requests/hour, 1M tokens/hour
* Anthropic: 500 requests/hour, 500K tokens/hour
* If any provider's rate limits are exceeded, all requests to that provider will be blocked

## Example 3: Failover Strategy

Provider configurations with budget-based failover:

```json theme={null}
{
  "governance": {
    "virtual_keys": [
      {
        "id": "vk-cost",
        "name": "cost-optimized-vk",
        "provider_configs": [
          {"id": 50, "provider": "openai-cheap",   "allowed_models": ["*"], "key_ids": ["*"], "weight": 1.0},
          {"id": 51, "provider": "openai-premium", "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.0, "rate_limit_id": "rl-premium"}
        ]
      }
    ],
    "budgets": [
      {"id": "b-cheap",   "provider_config_id": 50, "max_limit": 10, "reset_duration": "1d"},
      {"id": "b-premium", "provider_config_id": 51, "max_limit": 50, "reset_duration": "1d"}
    ],
    "rate_limits": [
      {"id": "rl-premium", "request_max_limit": 100, "request_reset_duration": "1h", "token_max_limit": 50000, "token_reset_duration": "1h"}
    ]
  }
}
```

Behavior:

* Primary: Use cheap provider until \$10 daily budget exhausted
* Fallback: Automatically switch to premium provider when cheap option unavailable. To enable this, you should not send provider name in the request body, read [Routing](by-subject/bifrost/features/bifrost-features-governance-routing.md) for more details.
* Cost containment: Prevent unexpected overspend on premium resources and limit the number of requests to the premium provider

## Key Benefits of Provider-Level Governance

* Granular Control: Set specific spending limits and rate limits per AI provider
* Automatic Fallback: Route to alternative providers when budgets or rate limits are exceeded
* Cost Control: Track and control spending by provider for better financial oversight
* Performance Testing: A/B testing across providers with controlled budgets
* Multi-Provider Strategies: Primary/backup provider configurations
* Cost-Tiered Access: Cheap providers for basic tasks, premium for complex workloads
