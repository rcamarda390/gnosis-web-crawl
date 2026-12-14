---
title: "Migrating to v1.5.0: Breaking Change 3: Virtual Key provider_configs is Deny-by-Default"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v1.5.0: Breaking Change 3: Virtual Key provider_configs is Deny-by-Default."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-3.md
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v1.5.0: Breaking Change 3: Virtual Key provider_configs is Deny-by-Default.

## Breaking Change 3: Virtual Key provider_configs is Deny-by-Default

In v1.4.x, a Virtual Key with no provider_configs had access to all providers. In v1.5.0, it blocks all providers.

Before: "provider_configs": [] → access to all providers

After: "provider_configs": [] → no provider access

To allow all providers, list each one explicitly:

```json theme={null}
{
  "provider_configs": [
    { "provider": "openai",    "allowed_models": ["*"], "key_ids": ["*"], "weight": 1.0 },
    { "provider": "anthropic", "allowed_models": ["*"], "key_ids": ["*"], "weight": 1.0 }
  ]
}
```

The automatic migration backfills all currently configured providers into any VK that has an empty provider_configs. However, any VK created after upgrading must include explicit provider configs.

## Breaking Change 4: WhiteList Validation

Two new validation rules are enforced on all allow-list fields. The API returns HTTP 400 if either is violated.

Rule 1: Wildcard cannot be mixed with other values

```json theme={null}
// ❌ Invalid
{ "allowed_models": ["*", "gpt-4o"] }

// ✅ Valid
{ "allowed_models": ["*"] }
```

Rule 2: No duplicate values

```json theme={null}
// ❌ Invalid
{ "allowed_models": ["gpt-4o", "gpt-4o"] }
```

Applies to: models, allowed_models, key_ids, tools_to_execute, tools_to_auto_execute, allowed_extra_headers.

## Breaking Change 5: weight is Now Nullable

The weight field on a Virtual Key provider config was previously a required float64. It is now an optional *float64.

* weight: 0.5 - provider participates in weighted load balancing
* weight: null / omitted - provider is accessible for direct routing but excluded from weighted selection

API response change: weight may now be null. Update any client code that assumes it is always a number.

## Breaking Change 6: Virtual Key budget Changed to Multi-Budget budgets

The budget model on Virtual Keys and provider configs has been restructured from a single budget to support multiple budgets with different reset intervals.

In v1.4.x, a Virtual Key had a single budget_id foreign key pointing to one budget, and each provider config also had a single budget_id. In v1.5.0, the association is inverted: budgets now reference their parent via virtual_key_id or provider_config_id, and both Virtual Keys and provider configs support an array of budgets.

The database migration runs automatically on startup, converting existing single-budget associations into the new multi-budget structure.

## API request changes

Creating a Virtual Key with a budget:

Before:

```json theme={null}
{
  "name": "my-key",
  "budget": {
    "max_limit": 100.0,
    "reset_duration": "1d"
  }
}
```

After:

```json theme={null}
{
  "name": "my-key",
  "budgets": [
    { "max_limit": 100.0, "reset_duration": "1d" },
    { "max_limit": 500.0, "reset_duration": "1M" }
  ]
}
```

Provider config budgets:

Before:

```json theme={null}
{
  "provider": "openai",
  "budget": { "max_limit": 50.0, "reset_duration": "1h" }
}
```

After:

```json theme={null}
{
  "provider": "openai",
  "budgets": [
    { "max_limit": 50.0, "reset_duration": "1h" }
  ]
}
```

## API response changes

| Field | v1.4.x | v1.5.0 |
| - | - | - |
| Virtual Key budget_id | Present | Removed |
| Virtual Key budget | Single object | Removed - replaced by budgets array |
| Virtual Key budgets | Not present | Array of budget objects |
| Provider config budget_id | Present | Removed |
| Provider config budget | Single object | Removed - replaced by budgets array |
| Provider config budgets | Not present | Array of budget objects |

> [!NOTE]
>
> calendar_aligned has moved from the budget level to the Virtual Key level. It now applies uniformly to all budgets under a VK.

## Viewing budget for a given key

Budgets are returned as part of the Virtual Key response on all admin endpoints:

* GET /api/governance/virtual-keys - list all VKs (includes budgets on each VK and each provider config)
* GET /api/governance/virtual-keys/{id} - get a single VK with full budget details
* GET /api/governance/virtual-keys/quota - self-service endpoint (authenticate with the VK value via x-bf-vk header)
