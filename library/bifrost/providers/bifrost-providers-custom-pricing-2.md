---
title: "Custom Pricing: Scope hierarchy"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Pricing: Scope hierarchy."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-3.md
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Pricing: Scope hierarchy.

## Scope hierarchy

Every override is assigned a scope kind that determines which requests it applies to. When Bifrost resolves pricing for a request, it evaluates all matching overrides and selects the one with the most specific scope. More specific scopes always win over broader ones. The virtual-key family is checked before the user family, which is checked before the provider/global scopes; within a family, more identifiers present means a more specific match.

```
virtual_key_provider_key  (most specific)
virtual_key_provider
virtual_key
user_provider_key
user_provider
user
provider_key
provider
global                    (least specific / catch-all)
```

Scope kinds and their required identifiers:

| Scope kind | Required | Description |
| - | - | - |
| global | - | Applies to every request regardless of provider, key, virtual key, or user |
| provider | provider_id | Applies to all keys under a specific provider |
| provider_key | provider_key_id | Applies to a specific provider API key only |
| user | user_id | Applies to all requests made by a specific user |
| user_provider | user_id + provider_id | Applies when a user's request routes to a specific provider |
| user_provider_key | user_id + provider_key_id | Applies when a user's request resolves to a specific provider API key |
| virtual_key | virtual_key_id | Applies to all requests made under a virtual key |
| virtual_key_provider | virtual_key_id + provider_id | Applies when a virtual key routes to a specific provider |
| virtual_key_provider_key | virtual_key_id + provider_key_id | Most specific: virtual key + exact provider API key |

> [!NOTE]
>
> Scope identifiers are exclusive to their scope kind - you cannot mix them. For example, virtual_key_provider requires virtual_key_id and provider_id and must not include provider_key_id.

## Providers that report their own cost

Some providers return a usage.cost with each response, and Bifrost uses it in place of catalog pricing whenever it is above zero, so overrides don't apply to them. If that figure is in another unit or currency, as with Cortecs credits, enable ignore_provider_cost on the provider. Bifrost then prices those requests from the catalog and your overrides. See [Ignore provider-reported cost](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md).

## Pattern matching

The pattern field controls which model names the override applies to. The match_type field controls how the pattern is interpreted.

| Match type | Behavior | Example |
| - | - | - |
| exact | Matches only the exact model name | gpt-4o matches only gpt-4o |
| wildcard | Prefix match - pattern must end with * | gpt-4* matches gpt-4o, gpt-4-turbo, gpt-4o-mini |

> [!NOTE]
>
> For wildcard patterns, append a * at the end of the prefix. For example, claude-3* will match all Claude 3 variants.

## Lookup precedence

When pricing resolves a request, it tries lookup candidates in this order against the catalog (built-in entries + your overrides):

1. The alias's canonical model_name (routing_info.resolved_key_alias.model_name)
2. The alias's wire model_id (routing_info.resolved_key_alias.model_id)
3. The model the caller sent (routing_info.model)

The first non-empty candidate that matches a catalog entry wins. The precedence solves the opaque deployment ID case: when an admin aliases an unrecognisable wire ID (e.g. an Azure deployment 12345-azure-prod) to a catalog-known canonical name (e.g. claude-sonnet-4-5) via [Static Aliasing](by-subject/bifrost/providers/bifrost-providers-aliasing-models.md), pricing hits the catalog via the canonical name even though the wire identifier wouldn't.

When no key-level alias matches, candidates (1) and (2) are absent and the lookup falls straight through to the model the caller sent — preserving pre-alias behavior.

Overrides are matched against the wire model (model_id when an alias matched, otherwise the caller-sent model) so per-deployment override pricing stays addressable regardless of how the catalog entry was found.
