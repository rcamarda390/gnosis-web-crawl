---
title: "Governance: GET /api/governance/pricing-overrides: responses (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/pricing-overrides: responses (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-24.md
  - by-subject/bifrost-api/general/bifrost-api-governance-26.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/pricing-overrides: responses (cont. 8).

## GET /api/governance/pricing-overrides: responses (cont. 8)

      - timezone: string. IANA location name (e.g. "UTC", "Asia/Shanghai"). Empty means UTC.
      - windows: array of object, required. At least one window is required. A schedule with no usable window cannot be evaluated, and an unevaluable schedule bills at peak, so an empty list would silently discard the discount rather than make every instant off-peak.
  - config_hash: string or null. Auto-managed hash for config-file-sourced overrides. Do not set manually.
  - created_at: string (date-time)
  - updated_at: string (date-time)
- count: integer. Number of overrides in this response
- total_count: integer. Total number of overrides matching the filters
- limit: integer. Page size used for this response
- offset: integer. Offset used for this response

Response 500: Internal server error. Schema: BifrostError

## POST /api/governance/pricing-overrides

Create pricing override

Creates a new pricing override. The most specific matching scope always wins during cost resolution.

Operation ID: createPricingOverride. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/governance/pricing-overrides: request body

Required: yes.

Content type: application/json. Schema: CreatePricingOverrideRequest
Request body for creating a pricing override.

## POST /api/governance/pricing-overrides: request body (cont. 1)

- name: string, required. Human-readable label
- scope_kind: PricingOverrideScopeKind, required. Scope that determines which requests a pricing override applies to. The virtual_key* family is checked before the user* family during cost resolution, which is checked before the provider/global scopes; within a family, more identifiers present means a more specific match.. One of: global, provider, provider_key, virtual_key, virtual_key_provider, virtual_key_provider_key, user, user_provider, user_provider_key
- user_id: string. Required for user* scopes
- virtual_key_id: string. Required for virtual_key* scopes
- provider_id: string. Required for provider, virtual_key_provider, and user_provider scopes
- provider_key_id: string. Required for provider_key, virtual_key_provider_key, and user_provider_key scopes
- match_type: string, required. One of: exact, wildcard
- pattern: string, required. Model name or wildcard prefix ending with * (e.g. "claude-3*")
- request_types: array of PricingOverrideRequestType, required. Request types this override applies to. At least one value is required.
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
  - input_cost_per_token_decisions: number. Input token cost for decision requests. A decision rate always wins over input_cost_per_token, whether it comes from the datasheet or an override; input_cost_per_token is only the fallback when no decision rate is set.
