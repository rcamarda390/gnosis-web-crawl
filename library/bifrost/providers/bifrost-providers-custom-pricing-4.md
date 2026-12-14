---
title: "Custom Pricing: Creating an override (cont. 3)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Pricing: Creating an override (cont. 3)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-3.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-5.md
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Pricing: Creating an override (cont. 3).

## Creating an override (cont. 3)

> [tab] config.json
>
> Pricing overrides are defined under governance.pricing_overrides. Each entry requires id, name, scope_kind, match_type, pattern, and request_types. The pricing_patch is a JSON-encoded string containing only the fields you want to override.
>
> ```json theme={null}
> {
>   "governance": {
>     "pricing_overrides": [
>       {
>         "id": "550e8400-e29b-41d4-a716-446655440000",
>         "name": "Global GPT-4o rate",
>         "scope_kind": "global",
>         "match_type": "exact",
>         "pattern": "gpt-4o",
>         "request_types": ["chat_completion"],
>         "pricing_patch": "{\"input_cost_per_token\":0.0000025,\"output_cost_per_token\":0.00001}"
>       },
>       {
>         "id": "660e8400-e29b-41d4-a716-446655440001",
>         "name": "All Claude models for prod VK",
>         "scope_kind": "virtual_key",
>         "virtual_key_id": "vk-abc123",
>         "match_type": "wildcard",
>         "pattern": "claude-3*",
>         "request_types": ["chat_completion"],
>         "pricing_patch": "{\"input_cost_per_token\":0.000003,\"output_cost_per_token\":0.000015}"
>       }
>     ]
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | id | string | Yes | Unique override ID (UUID recommended) |
> | name | string | Yes | Human-readable label |
> | scope_kind | string | Yes | One of: global, provider, provider_key, user, user_provider, user_provider_key, virtual_key, virtual_key_provider, virtual_key_provider_key |
> | user_id | string | Conditional | Required for user* scopes |
> | virtual_key_id | string | Conditional | Required for virtual_key* scopes |
> | provider_id | string | Conditional | Required for provider, virtual_key_provider, and user_provider scopes |
> | provider_key_id | string | Conditional | Required for provider_key, virtual_key_provider_key, and user_provider_key scopes |
> | match_type | string | Yes | exact or wildcard |

## Creating an override (cont. 4)

> | pattern | string | Yes | Model name or wildcard prefix ending with * |
> | request_types | array | Yes | Request types this override applies to. At least one value required. |
> | pricing_patch | string | No | JSON-encoded pricing fields to override |
> | config_hash | string | No | Auto-managed. Do not set manually |

## Pricing fields reference

Any field you set (including 0) is applied as an override; omitted fields are left unchanged. Cost fields are per unit in USD, except cost_per_request, which is a flat fee applied once per billed request; multiplier fields are dimensionless.
