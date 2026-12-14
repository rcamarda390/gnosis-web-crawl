---
title: "Custom Pricing: Flat rate for all Anthropic models"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Pricing: Flat rate for all Anthropic models."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-9.md
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Pricing: Flat rate for all Anthropic models.

## Flat rate for all Anthropic models

Apply a single input/output rate to every Claude model globally:

```json theme={null}
{
  "id": "anthropic-flat-rate",
  "name": "Anthropic flat rate",
  "scope_kind": "provider",
  "provider_id": "anthropic",
  "match_type": "wildcard",
  "pattern": "claude*",
  "request_types": ["chat_completion", "text_completion", "responses"],
  "pricing_patch": "{\"input_cost_per_token\":0.000003,\"output_cost_per_token\":0.000015}"
}
```

## Per-virtual-key negotiated rate

A specific virtual key has negotiated lower prices for GPT-4o:

```json theme={null}
{
  "id": "vk-prod-gpt4o-rate",
  "name": "Prod VK - GPT-4o negotiated rate",
  "scope_kind": "virtual_key",
  "virtual_key_id": "vk-abc123",
  "match_type": "exact",
  "pattern": "gpt-4o",
  "request_types": ["chat_completion"],
  "pricing_patch": "{\"input_cost_per_token\":0.000002,\"output_cost_per_token\":0.000008}"
}
```

## Image generation override

Override costs for a specific image model at global scope:

```json theme={null}
{
  "id": "dall-e-3-rate",
  "name": "DALL-E 3 custom rate",
  "scope_kind": "global",
  "match_type": "exact",
  "pattern": "dall-e-3",
  "request_types": ["image_generation"],
  "pricing_patch": "{\"output_cost_per_image_high_quality\":0.04,\"output_cost_per_image_medium_quality\":0.02}"
}
```

## Halving costs outside peak hours

Mirrors DeepSeek's published schedule: base rates are the peak prices, and everything outside Monday-Friday 01:00-04:00 and 06:00-10:00 UTC bills at half.

```json theme={null}
{
  "name": "DeepSeek peak/off-peak",
  "scope_kind": "provider",
  "provider_id": "deepseek",
  "match_type": "wildcard",
  "pattern": "deepseek-v4*",
  "request_types": ["chat_completion"],
  "pricing_patch": {
    "input_cost_per_token": 0.00000044,
    "cache_read_input_token_cost": 0.000000014,
    "output_cost_per_token": 0.00000132,
    "off_peak_cost_multiplier": 0.5,
    "peak_hours": {
      "timezone": "UTC",
      "windows": [
        { "days": [1, 2, 3, 4, 5], "start": "01:00", "end": "04:00" },
        { "days": [1, 2, 3, 4, 5], "start": "06:00", "end": "10:00" }
      ]
    }
  }
}
```

## Global catch-all for a new model

Use a global override to add pricing for a model not yet in the built-in catalog:

```json theme={null}
{
  "id": "my-new-model-rate",
  "name": "my-new-model pricing",
  "scope_kind": "global",
  "match_type": "exact",
  "pattern": "my-new-model-v1",
  "request_types": ["chat_completion"],
  "pricing_patch": "{\"input_cost_per_token\":0.000001,\"output_cost_per_token\":0.000005}"
}
```

## Next steps

* [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) - Attach virtual-key-scoped overrides to virtual keys for per-customer pricing
* [Budget and Limits](by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md) - Understand how costs are tracked against budgets
* [Model Catalog](by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog.md) - Deep dive into how pricing resolution and cost calculation work internally
