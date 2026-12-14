---
title: "Virtual Keys: Configuration (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-3.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] API
>
> Create Virtual Key (attached to team):
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/governance/virtual-keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Engineering Team API",
>     "description": "Main API key for engineering team",
>     "provider_configs": [
>       {
>         "provider": "openai",
>         "weight": 0.5,
>         "allowed_models": ["gpt-4o-mini"],
>         "key_ids": ["8c52039e-38c6-48b2-8016-0bd884b7befb"]
>       },
>       {
>         "provider": "anthropic",
>         "weight": 0.5,
>         "allowed_models": ["claude-3-sonnet-20240229"],
>         "key_ids": ["*"]
>       }
>     ],
>     "team_id": "team-eng-001",
>     "budgets": [
>       {
>         "max_limit": 100.00,
>         "reset_duration": "1M"
>       }
>     ],
>     "rate_limit": {
>       "token_max_limit": 10000,
>       "token_reset_duration": "1h",
>       "request_max_limit": 100,
>       "request_reset_duration": "1m"
>     },
>     "is_active": true
>   }'
> ```
>
> Create Virtual Key (directly attached to customer):
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/governance/virtual-keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Executive API Key",
>     "description": "Direct customer-level API access",
>     "provider_configs": [
>       {
>         "provider": "openai",
>         "weight": 0.5,
>         "allowed_models": ["gpt-4o"],
>         "key_ids": ["*"]
>       },
>       {
>         "provider": "anthropic",
>         "weight": 0.5,
>         "allowed_models": ["claude-3-opus-20240229"],
>         "key_ids": ["*"]
>       }
>     ],
>     "customer_id": "customer-acme-corp",
>     "budgets": [
>       {
>         "max_limit": 500.00,
>         "reset_duration": "1M"
>       }
>     ],
>     "is_active": true
>   }'
> ```
>
> > Note:
> >
> > * team_id and customer_id are mutually exclusive - a VK can only belong to one team OR one customer, not both.

## Configuration (cont. 2)

> > * key_ids belongs inside each provider_configs entry and restricts that provider to the listed API key IDs. Use ["*"] to allow all keys for that provider. An empty array [] or an omitted field denies all keys.
> > * budgets is always an array, both at the Virtual Key level and inside a provider config. The old singular budget and budget_id request fields are ignored. See the [v1.5.0 migration guide](by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md) for the before-and-after shapes.
>
> Update Virtual Key:
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id} \
>   -H "Content-Type: application/json" \
>   -d '{
>     "description": "Updated description",
>     "budgets": [
>       {
>         "max_limit": 150.00,
>         "reset_duration": "1M"
>       }
>     ]
>   }'
> ```
>
> See [Create virtual key](https://docs.getbifrost.ai/api-reference/governance/create-virtual-key.md) and [Update virtual key](https://docs.getbifrost.ai/api-reference/governance/update-virtual-key.md) for the complete request and response schemas.
>
> Get Virtual Keys:
>
> ```bash theme={null}
> # List all virtual keys
> curl http://localhost:8080/api/governance/virtual-keys
>
> # Get specific virtual key
> curl http://localhost:8080/api/governance/virtual-keys/{vk_id}
> ```
>
> Delete Virtual Key:
>
> ```bash theme={null}
> curl -X DELETE http://localhost:8080/api/governance/virtual-keys/{vk_id}
> ```
