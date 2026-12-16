---
title: "Governance: PUT /api/governance/pricing-overrides/{id}: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/pricing-overrides/{id}: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-33.md
  - by-subject/bifrost-api/general/bifrost-api-governance-35.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/pricing-overrides/{id}: responses (cont. 1).

## PUT /api/governance/pricing-overrides/{id}: responses (cont. 1)

- message: string
- pricing_override: PricingOverride. A pricing override that applies custom rates to matching requests.
  - id: string. Unique override ID (UUID)
  - name: string. Human-readable label
  - scope_kind: PricingOverrideScopeKind. Scope that determines which requests a pricing override applies to. The virtual_key* family is checked before the user* family during cost resolution, which is checked before the provider/global scopes; within a family, more identifiers present means a more specific match.. One of: global, provider, provider_key, virtual_key, virtual_key_provider, virtual_key_provider_key, user, user_provider, user_provider_key
    - (fields of PricingOverrideScopeKind listed above)
  - user_id: string or null. Required for user* scopes
  - virtual_key_id: string or null. Required for virtual_key* scopes
  - provider_id: string or null. Required for provider, virtual_key_provider, and user_provider scopes
  - provider_key_id: string or null. Required for provider_key, virtual_key_provider_key, and user_provider_key scopes
  - match_type: string. How the pattern is matched against the model name. One of: exact, wildcard
  - pattern: string. Model name or wildcard prefix (e.g. "gpt-4o" or "claude-3*")
  - request_types: array of PricingOverrideRequestType. Request types this override applies to. At least one value is required.
    - (fields of PricingOverrideRequestType listed above)
  - pricing_patch: string. JSON-encoded pricing fields to override (as stored in the database)
  - patch: PricingPatch. Pricing fields to override. All non-null fields are applied. Usage-based values are costs per unit in USD. cost_per_request is a flat fee in USD applied once per billed request.
    - (fields of PricingPatch listed above)
  - config_hash: string or null. Auto-managed hash for config-file-sourced overrides. Do not set manually.
  - created_at: string (date-time)
  - updated_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

## PUT /api/governance/pricing-overrides/{id}: responses (cont. 2)

Response 404: Pricing override not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/governance/pricing-overrides/{id}

Delete pricing override

Deletes a pricing override by ID.

Operation ID: deletePricingOverride. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/governance/pricing-overrides/{id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| id | path | yes | string | Pricing override ID |

### DELETE /api/governance/pricing-overrides/{id}: responses

Response 200: Pricing override deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 500: Internal server error. Schema: BifrostError

## GET /api/governance/providers

List provider governance

Returns a list of all providers with their governance settings (budget and rate limits).

Operation ID: listProviderGovernance. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/governance/providers: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| from_memory | query | no | boolean | If true, returns provider governance from in-memory cache instead of database Default: false |

## GET /api/governance/providers: responses

Response 200: Successful response

Content type: application/json. Schema: ListProviderGovernanceResponse
Response containing list of provider governance settings
