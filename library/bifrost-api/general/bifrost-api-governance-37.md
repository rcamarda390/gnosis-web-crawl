---
title: "Governance: PUT /api/governance/providers/{provider_name}: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/providers/{provider_name}: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-36.md
  - by-subject/bifrost-api/general/bifrost-api-governance-38.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/providers/{provider_name}: responses (cont. 1).

## PUT /api/governance/providers/{provider_name}: responses (cont. 1)

- provider: string. Provider name
- budgets: array of Budget. Budget configurations for this provider. Each entry has a unique reset_duration.
  - id: string, required
  - max_limit: number, required. Maximum budget in dollars
  - reset_duration: string, required. Reset duration (e.g., "30s", "5m", "1h", "1d", "1w", "1M", "1Q")
  - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
    - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
  - last_reset: string (date-time), required
  - current_usage: number, required
  - override_amount: number. Additional spend added on top of max_limit while the override is active. Omitted when no override is set.
  - override_mode: string. How long the override stays active. cycles keeps it active for a finite number of reset windows; forever keeps it active until it is removed. Omitted when no override is set.. One of: cycles, forever
  - override_cycles_remaining: integer. Reset windows the override is still valid for, including the current one. Positive only for cycles mode; recomputed from the original grant on every reset, never decremented in place.
  - override_cycles_total: integer. Number of reset windows the current cycles override was granted for. Immutable for the life of the grant.
  - override_anchor_reset: string (date-time). Reset-window boundary at which the current cycles override was granted. Immutable for the life of the grant.
  - team_id: string. Team that owns this budget, when the budget is team-scoped

## PUT /api/governance/providers/{provider_name}: responses (cont. 2)

  - virtual_key_id: string. Virtual key that owns this budget, when the budget is virtual-key-scoped
  - provider_config_id: integer. Provider config that owns this budget, when the budget is provider-config-scoped
  - config_hash: string or null, required
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
- budget: Budget. Budget configuration
  - (fields of Budget listed above)
- rate_limit: RateLimit. Rate limit configuration
  - id: string, required
  - token_max_limit: integer (int64)
  - token_reset_duration: string
  - token_current_usage: integer (int64), required
  - token_last_reset: string (date-time), required
  - request_max_limit: integer or null (int64)
  - request_reset_duration: string or null
  - request_current_usage: integer (int64), required
  - request_last_reset: string (date-time), required
  - config_hash: string or null, required
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
- calendar_aligned: boolean. When true, all budgets reset at clean calendar boundaries (midnight UTC for day, Monday for week, 1st for month, Jan 1 for year).. Default: false

Response 400: Bad request. Schema: BifrostError

Response 404: Provider not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## DELETE /api/governance/providers/{provider_name}

Delete provider governance

Removes governance settings (budget and rate limits) for a specific provider.

Operation ID: deleteProviderGovernance. Auth: ManagementBearerAuth or BasicAuth.

### DELETE /api/governance/providers/{provider_name}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| provider_name | path | yes | string | Provider name |

### DELETE /api/governance/providers/{provider_name}: responses

Response 200: Provider governance deleted successfully

Content type: application/json. Schema: MessageResponse
Simple message response

- message: string

Response 404: Provider not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
