---
title: "Governance: POST /api/governance/model-configs: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/model-configs: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-15.md
  - by-subject/bifrost-api/general/bifrost-api-governance-17.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/model-configs: responses (cont. 1).

## POST /api/governance/model-configs: responses (cont. 1)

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

## POST /api/governance/model-configs: responses (cont. 2)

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
    - provider_config_id: integer. Provider config that owns this budget, when the budget is provider-config-scoped
    - config_hash: string or null, required
    - created_at: string (date-time), required
    - updated_at: string (date-time), required
