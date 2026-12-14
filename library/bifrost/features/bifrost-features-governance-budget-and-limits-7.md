---
title: "Budget and Limits: Configuration Guide (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits: Configuration Guide (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-6.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-8.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits: Configuration Guide (cont. 1).

## Configuration Guide (cont. 1)

> [tab] API
>
> Use the Bifrost HTTP API to programmatically manage provider-level governance configurations.
>
> ### Create Virtual Key with Provider Configs
>
> ```bash theme={null}
> curl -X POST "https://your-bifrost-instance.com/api/governance/virtual-keys" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "marketing-team-vk",
>     "description": "Marketing team virtual key with provider-specific limits",
>     "calendar_aligned": true,
>     "provider_configs": [
>       {
>         "provider": "openai",
>         "weight": 0.7,
>         "allowed_models": ["gpt-4", "gpt-3.5-turbo"],
>         "key_ids": ["*"],
>         "budgets": [
>           {
>             "max_limit": 500.00,
>             "reset_duration": "1M"
>           }
>         ],
>         "rate_limit": {
>           "token_max_limit": 1000000,
>           "token_reset_duration": "1h",
>           "request_max_limit": 1000,
>           "request_reset_duration": "1h"
>         }
>       },
>       {
>         "provider": "anthropic",
>         "weight": 0.3,
>         "allowed_models": ["claude-3-opus", "claude-3-sonnet"],
>         "key_ids": ["*"],
>         "budgets": [
>           {
>             "max_limit": 200.00,
>             "reset_duration": "1M"
>           }
>         ],
>         "rate_limit": {
>           "token_max_limit": 500000,
>           "token_reset_duration": "1h",
>           "request_max_limit": 500,
>           "request_reset_duration": "1h"
>         }
>       }
>     ],
>     "budgets": [
>       {
>         "max_limit": 1000.00,
>         "reset_duration": "1M"
>       }
>     ],
>     "is_active": true
>   }'
> ```
>
> Calendar alignment affects only d / w / M / Q / Y reset durations (see Calendar-aligned budgets); sub-day windows remain rolling. The virtual-key-level setting applies to its direct budgets, provider-config budgets, and rate limits.
>
> ### Update Provider Configuration
>
> ```bash theme={null}

## Configuration Guide (cont. 2)

> curl -X PUT "https://your-bifrost-instance.com/api/governance/virtual-keys/{vk_id}" \
>   -H "Content-Type: application/json" \
>   -d '{
>     "provider_configs": [
>       {
>         "id": 1,
>         "provider": "openai",
>         "weight": 0.8,
>         "allowed_models": ["gpt-4", "gpt-3.5-turbo"],
>         "key_ids": ["*"],
>         "budgets": [
>           {
>             "max_limit": 600.00,
>             "reset_duration": "1M"
>           }
>         ],
>         "rate_limit": {
>           "token_max_limit": 1200000,
>           "token_reset_duration": "1h"
>         }
>       }
>     ]
>   }'
> ```
>
> ### API Response Structure
>
> ```json theme={null}
> {
>   "message": "Virtual key created successfully",
>   "virtual_key": {
>     "id": "vk_123",
>     "name": "marketing-team-vk",
>     "value": "vk_abc123def456",
>     "calendar_aligned": true,
>     "provider_configs": [
>       {
>         "id": 1,
>         "provider": "openai",
>         "weight": 0.7,
>         "allowed_models": ["gpt-4", "gpt-3.5-turbo"],
>         "allow_all_keys": true,
>         "budgets": [
>           {
>             "id": "budget_789",
>             "max_limit": 500.00,
>             "current_usage": 0.00,
>             "reset_duration": "1M",
>             "last_reset": "2024-01-01T00:00:00Z"
>           }
>         ],
>         "rate_limit": {
>           "id": "rate_limit_456",
>           "token_max_limit": 1000000,
>           "token_current_usage": 0,
>           "token_reset_duration": "1h",
>           "token_last_reset": "2024-01-01T00:00:00Z",
>           "request_max_limit": 1000,
>           "request_current_usage": 0,
>           "request_reset_duration": "1h",
>           "request_last_reset": "2024-01-01T00:00:00Z"
>         }
>       }
>     ],
>     "budgets": [
>       {
>         "id": "budget_vk_123",
>         "max_limit": 1000.00,
>         "current_usage": 0.00,
>         "reset_duration": "1M",
>         "last_reset": "2024-01-01T00:00:00Z"
