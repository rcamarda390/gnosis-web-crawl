---
title: "Governance: GET /api/governance/pricing-overrides: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/pricing-overrides: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-20.md
  - by-subject/bifrost-api/general/bifrost-api-governance-22.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/pricing-overrides: parameters.

## GET /api/governance/pricing-overrides: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| scope_kind | query | no | PricingOverrideScopeKind | Filter by scope kind One of: global, provider, provider_key, virtual_key, virtual_key_provider, virtual_key_provider_key, user, user_provider, user_provider_key |
| user_id | query | no | string | Filter by user ID (for user* scopes) |
| virtual_key_id | query | no | string | Filter by virtual key ID (for virtual_key* scopes) |
| provider_id | query | no | string | Filter by provider ID |
| provider_key_id | query | no | string | Filter by provider key ID |
| search | query | no | string | Case-insensitive substring match against the pricing override name. A non-empty value switches the response to the paginated shape. |
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. A non-empty limit, offset, or search value switches the response to the paginated shape. Default: 25 |
| offset | query | no | integer | Number of results to skip Default: 0 |

## GET /api/governance/pricing-overrides: responses

Response 200: Successful response

Content type: application/json. Schema: ListPricingOverridesResponse
When limit, offset, or search is supplied, count reflects the returned page while total_count reflects the full matching set. Otherwise (backward-compatible, non-paginated path) total_count equals count and limit/offset describe the full unpaged result.

## GET /api/governance/pricing-overrides: responses (cont. 1)

- pricing_overrides: array of PricingOverride
  - id: string. Unique override ID (UUID)
  - name: string. Human-readable label
  - scope_kind: PricingOverrideScopeKind. Scope that determines which requests a pricing override applies to. The virtual_key* family is checked before the user* family during cost resolution, which is checked before the provider/global scopes; within a family, more identifiers present means a more specific match.. One of: global, provider, provider_key, virtual_key, virtual_key_provider, virtual_key_provider_key, user, user_provider, user_provider_key
  - user_id: string or null. Required for user* scopes
  - virtual_key_id: string or null. Required for virtual_key* scopes
  - provider_id: string or null. Required for provider, virtual_key_provider, and user_provider scopes
  - provider_key_id: string or null. Required for provider_key, virtual_key_provider_key, and user_provider_key scopes
  - match_type: string. How the pattern is matched against the model name. One of: exact, wildcard
  - pattern: string. Model name or wildcard prefix (e.g. "gpt-4o" or "claude-3*")
  - request_types: array of PricingOverrideRequestType. Request types this override applies to. At least one value is required.
  - pricing_patch: string. JSON-encoded pricing fields to override (as stored in the database)
  - patch: PricingPatch. Pricing fields to override. All non-null fields are applied. Usage-based values are costs per unit in USD. cost_per_request is a flat fee in USD applied once per billed request.
    - input_cost_per_token: number
    - output_cost_per_token: number
    - input_cost_per_token_batches: number
    - output_cost_per_token_batches: number
    - input_cost_per_token_priority: number
    - output_cost_per_token_priority: number
    - input_cost_per_token_ultrafast: number
    - output_cost_per_token_ultrafast: number
    - input_cost_per_token_flex: number
    - output_cost_per_token_flex: number
