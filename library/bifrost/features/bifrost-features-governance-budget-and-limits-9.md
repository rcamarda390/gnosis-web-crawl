---
title: "Budget and Limits: Configuration Guide (cont. 5)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits: Configuration Guide (cont. 5)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-8.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-10.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits: Configuration Guide (cont. 5).

## Configuration Guide (cont. 5)

>         "request_reset_duration": "1h"
>       },
>       {
>         "id": "rl-pc-anthropic",
>         "token_max_limit": 1000000,
>         "token_reset_duration": "1h",
>         "request_max_limit": 1000,
>         "request_reset_duration": "1h"
>       }
>     ]
>   }
> }
> ```
>
> Budgets and rate limits live as separate top-level arrays inside governance. Virtual keys and provider configs reference them by id (rate_limit_id) or are referenced back (virtual_key_id / provider_config_id on each budgets[] entry). Set optional calendar_aligned on the owning virtual key—not on individual budget or rate-limit entries—to enable calendar-aligned behavior for all of its supported reset windows.
>
> ### Advanced Configuration Examples
>
> #### Cost-Optimized Setup
>
> ```json theme={null}
> {
>   "governance": {
>     "virtual_keys": [
>       {
>         "id": "vk-cost-opt",
>         "name": "cost-optimized-vk",
>         "provider_configs": [
>           {"id": 10, "provider": "openai-gpt-3.5", "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.8, "rate_limit_id": "rl-cheap"},
>           {"id": 11, "provider": "openai-gpt-4",   "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.2, "rate_limit_id": "rl-premium"}
>         ]
>       }
>     ],
>     "budgets": [
>       {"id": "b-cheap",   "provider_config_id": 10, "max_limit": 50.00,  "reset_duration": "1d"},
>       {"id": "b-premium", "provider_config_id": 11, "max_limit": 200.00, "reset_duration": "1d"}
>     ],
>     "rate_limits": [
>       {"id": "rl-cheap",   "request_max_limit": 1000, "request_reset_duration": "1h"},
>       {"id": "rl-premium", "request_max_limit": 100,  "request_reset_duration": "1h"}
>     ]
>   }
> }
> ```
>
> #### High-Volume Production Setup
>
> ```json theme={null}
> {
>   "governance": {
>     "virtual_keys": [
>       {
>         "id": "vk-prod-hv",
>         "name": "production-high-volume-vk",
>         "provider_configs": [

## Configuration Guide (cont. 6)

>           {"id": 20, "provider": "openai",       "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.5, "rate_limit_id": "rl-openai"},
>           {"id": 21, "provider": "anthropic",    "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.3, "rate_limit_id": "rl-anthropic"},
>           {"id": 22, "provider": "azure-openai", "allowed_models": ["*"], "key_ids": ["*"], "weight": 0.2, "rate_limit_id": "rl-azure"}
>         ]
>       }
>     ],
>     "budgets": [
>       {"id": "b-openai",    "provider_config_id": 20, "max_limit": 5000.00, "reset_duration": "1M"},
>       {"id": "b-anthropic", "provider_config_id": 21, "max_limit": 3000.00, "reset_duration": "1M"},
>       {"id": "b-azure",     "provider_config_id": 22, "max_limit": 2000.00, "reset_duration": "1M"}
>     ],
>     "rate_limits": [
>       {"id": "rl-openai",    "token_max_limit": 10000000, "token_reset_duration": "1h", "request_max_limit": 10000, "request_reset_duration": "1h"},
>       {"id": "rl-anthropic", "token_max_limit": 6000000,  "token_reset_duration": "1h", "request_max_limit": 6000,  "request_reset_duration": "1h"},
>       {"id": "rl-azure",     "token_max_limit": 4000000,  "token_reset_duration": "1h", "request_max_limit": 4000,  "request_reset_duration": "1h"}
>     ]
>   }
> }
> ```
>
> Validation Rules:
>
> * Budget limits must be positive numbers
> * Reset durations must be valid time formats
> * Rate limits must be positive integers
> * Provider names must match configured providers
