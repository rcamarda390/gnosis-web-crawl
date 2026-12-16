---
title: "Governance: PUT /api/governance/model-configs/{mc_id}: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/model-configs/{mc_id}: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-18.md
  - by-subject/bifrost-api/general/bifrost-api-governance-20.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/model-configs/{mc_id}: request body.

## PUT /api/governance/model-configs/{mc_id}: request body

Required: yes.

Content type: application/json. Schema: UpdateModelConfigRequest
Request to update an existing model config. Scope and scope_id are identity fields and cannot be changed.

- model_name: string. Name of the model
- provider: string. Provider name
- budgets: array of CreateBudgetRequest. Full desired set of budgets (reconciled server-side). Send an empty array to remove all budgets.
  - id: string. Updates only. ID of an existing budget on this entity to update in place; an ID that belongs to another entity is rejected with 400. When omitted, an existing budget is matched by reset_duration.
  - max_limit: number, required
  - reset_duration: string, required
  - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
    - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
- rate_limit: UpdateRateLimitRequest. Update rate limit request
  - token_max_limit: integer (int64)
  - token_reset_duration: string
  - request_max_limit: integer (int64)
  - request_reset_duration: string
- reset_budget_usage: boolean. When true, zeroes current usage on the budgets reconciled by this update. The reset window is left alone: last_reset only ever advances, and never as a side effect of a configuration write, so the current window keeps its existing start and end.

## PUT /api/governance/model-configs/{mc_id}: responses

Response 200: Model config updated successfully

Content type: application/json. Schema: ModelConfigResponse
Response containing a created/updated model config

## PUT /api/governance/model-configs/{mc_id}: responses (cont. 1)

- message: string
- model_config: ModelConfig. Model configuration with budget and rate limit settings
  - id: string. Unique identifier for the model config
  - model_name: string. Name of the model. Use * to match all models.
  - provider: string. Provider name (optional - applies to all providers if not specified)
  - scope: string. Scope where this limit applies. global covers all traffic; virtual_key scopes to a single virtual key; project scopes to a governance project (Enterprise only); access_profile rows are materialized from an access profile and are read-only here, editable only through the profile's own override endpoints (Enterprise only); user is a legacy per-user scope that can no longer be created (Enterprise only).. One of: global, virtual_key, project, access_profile, user. Default: "global"
  - scope_id: string, nullable. ID of the scope target — a virtual key ID for virtual_key, a user access profile ID for access_profile, a user ID for legacy user rows. Required when scope is not global.
  - scope_name: string, nullable. Resolved human-readable name of the scope target (read-only, set by server).
  - source_type: string. What materialized this limit, when it was not authored directly — e.g. access_profile. Read-only; omitted for limits with no upstream source.
  - source_id: string. ID of the source named by source_type (read-only).
  - source_name: string. Human-readable label for source_id (read-only).
  - calendar_aligned: boolean. When true, all budgets reset at clean calendar boundaries (midnight UTC for day, Monday for week, 1st for month, Jan 1 for year).. Default: false
  - budgets: array of Budget. Budget configurations for this model limit. Each entry must have a unique reset_duration.
    - id: string, required
    - max_limit: number, required. Maximum budget in dollars
    - reset_duration: string, required. Reset duration (e.g., "30s", "5m", "1h", "1d", "1w", "1M", "1Q")
