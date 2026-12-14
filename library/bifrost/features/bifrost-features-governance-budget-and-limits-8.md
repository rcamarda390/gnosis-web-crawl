---
title: "Budget and Limits: Configuration Guide (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits: Configuration Guide (cont. 3)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-7.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-9.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits: Configuration Guide (cont. 3).

## Configuration Guide (cont. 3)

>       }
>     ]
>   }
> }
> ```
>
> ### Field Descriptions
>
> | Field | Type | Description |
> | - | - | - |
> | provider | string | AI provider name (e.g., "openai", "anthropic") |
> | weight | float | Load balancing weight (0.0-1.0) |
> | allowed_models | array | Specific models allowed for this provider |
> | key_ids | array | Provider API key IDs allowed for this config. ["*"] allows all; empty or omitted denies all |
> | calendar_aligned | boolean | Virtual-key-level setting. When true, all supported budget and rate-limit windows owned by the virtual key reset at calendar boundaries in UTC |
> | budgets[].max_limit | float | Maximum spend in USD |
> | budgets[].reset_duration | string | Reset period (e.g., "1h", "1d", "1M") |
> | rate_limit.token_max_limit | integer | Maximum tokens per period |
> | rate_limit.request_max_limit | integer | Maximum requests per period |
>
> Virtual Key and provider-config budgets use the budgets array in both requests and responses. The pre-v1.5.0 singular budget and budget_id fields are not part of these request schemas. See [Create virtual key](https://docs.getbifrost.ai/api-reference/governance/create-virtual-key.md) and [Update virtual key](https://docs.getbifrost.ai/api-reference/governance/update-virtual-key.md) for the complete schema.

## Configuration Guide (cont. 4)

> [tab] config.json
>
> Configure provider-level governance through Bifrost's configuration file for declarative management.
>
> ### Basic Configuration Structure
>
> ```json theme={null}
> {
>   "governance": {
>     "virtual_keys": [
>       {
>         "id": "vk-dev-001",
>         "name": "development-team-vk",
>         "description": "Development team with multi-provider setup",
>         "is_active": true,
>         "calendar_aligned": true,
>         "rate_limit_id": "rl-vk-dev",
>         "provider_configs": [
>           {
>             "id": 1,
>             "provider": "openai",
>             "weight": 0.6,
>             "allowed_models": ["gpt-4", "gpt-3.5-turbo"],
>             "key_ids": ["*"],
>             "rate_limit_id": "rl-pc-openai"
>           },
>           {
>             "id": 2,
>             "provider": "anthropic",
>             "weight": 0.4,
>             "allowed_models": ["claude-3-opus", "claude-3-sonnet"],
>             "key_ids": ["*"],
>             "rate_limit_id": "rl-pc-anthropic"
>           }
>         ]
>       }
>     ],
>     "budgets": [
>       {
>         "id": "budget-vk-dev",
>         "virtual_key_id": "vk-dev-001",
>         "max_limit": 2000.00,
>         "reset_duration": "1M"
>       },
>       {
>         "id": "budget-pc-openai",
>         "provider_config_id": 1,
>         "max_limit": 1000.00,
>         "reset_duration": "1M"
>       },
>       {
>         "id": "budget-pc-anthropic",
>         "provider_config_id": 2,
>         "max_limit": 500.00,
>         "reset_duration": "1M"
>       }
>     ],
>     "rate_limits": [
>       {
>         "id": "rl-vk-dev",
>         "token_max_limit": 5000000,
>         "token_reset_duration": "1h",
>         "request_max_limit": 3000,
>         "request_reset_duration": "1h"
>       },
>       {
>         "id": "rl-pc-openai",
>         "token_max_limit": 2000000,
>         "token_reset_duration": "1h",
>         "request_max_limit": 2000,
