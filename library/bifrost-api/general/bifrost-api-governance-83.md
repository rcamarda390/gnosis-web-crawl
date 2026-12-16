---
title: "Governance: PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-82.md
  - by-subject/bifrost-api/general/bifrost-api-governance-84.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override: parameters.

## PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| vk_id | path | yes | string | Virtual key ID |
| budget_id | path | yes | string | ID of a budget owned by the virtual key |

## PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override: request body

Required: yes.

Content type: application/json. Schema: BudgetOverrideRequest
Replaces the active override on one budget. The override is additive: it does not change the budget's max_limit, current_usage, or reset schedule. Sending this request against a budget that already has an override replaces that override entirely.

- amount: number, required. Additional spend in dollars added on top of max_limit while the override is active. Must be greater than 0 and finite.
- mode: string, required. cycles keeps the override active for cycles reset windows starting with the current one. forever keeps it active until it is removed with a DELETE.. One of: cycles, forever
- cycles: integer. Number of reset windows the override stays active for, counting the current window as the first. Required and must be greater than 0 when mode is cycles; must be omitted or 0 when mode is forever.

## PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override: responses

Response 200: Budget override applied successfully

Content type: application/json. Schema: BudgetOverrideResponse
The persisted budget and the additive limit now in force.

## PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override: responses (cont. 1)

- budget: Budget, required. Budget configuration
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
  - virtual_key_id: string. Virtual key that owns this budget, when the budget is virtual-key-scoped

## PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override: responses (cont. 2)

  - provider_config_id: integer. Provider config that owns this budget, when the budget is provider-config-scoped
  - config_hash: string or null, required
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
- effective_max_limit: number, required. max_limit plus override_amount while an override is active; equal to max_limit otherwise.

Response 400: Bad request. Schema: BifrostError

Response 404: Virtual key or budget not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
