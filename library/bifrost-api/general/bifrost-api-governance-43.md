---
title: "Governance: POST /api/governance/teams: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/teams: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-42.md
  - by-subject/bifrost-api/general/bifrost-api-governance-44.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/teams: responses (cont. 4).

## POST /api/governance/teams: responses (cont. 4)

      - assigned_user: object or null. The user this virtual key is assigned to, or null when it is assigned to a team, a customer, or nothing. Read-only and resolved per request. Enterprise only; always null in the open-source build, which has no user directory. Omitted entirely when the assignee lookup could not be completed, so null always means "nobody is assigned" and an absent field means "not known" - clients should refetch the assignee for the key rather than reading its absence as unassigned.
      - config_hash: string, required
      - created_by_user_id: string. User that created this virtual key, when available
      - created_at: string (date-time), required
      - updated_at: string (date-time), required
    - virtual_key_count: integer. Number of virtual keys owned by this customer. Always populated.
    - config_hash: string
    - created_at: string (date-time)
    - updated_at: string (date-time)
  - budgets: array of Budget. Budgets owned by this team
    - (fields of Budget listed above)
  - virtual_keys: array of VirtualKey or null. Virtual keys assigned to this team. This field may be omitted or returned as null in some responses (for example, when a team is embedded inside a virtual-key response) to avoid nested virtual_keys recursion.
    - (fields of VirtualKey listed above)
  - profile: object
  - config: object
  - claims: object
  - config_hash: string or null
  - created_at: string (date-time)
  - updated_at: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/governance/teams/{team_id}

Get team

Returns a specific team by ID.

Operation ID: getTeam. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/governance/teams/{team_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| team_id | path | yes | string | Team ID |

## GET /api/governance/teams/{team_id}: responses

Response 200: Successful response

Content type: application/json. Schema: object

## GET /api/governance/teams/{team_id}: responses (cont. 1)

- team: Team. Team configuration
  - id: string
  - name: string
  - customer_id: string
  - customer: Customer. Customer configuration
    - id: string
    - name: string
    - budget_id: string
    - budget: Budget. Budget configuration
      - id: string, required
      - max_limit: number, required. Maximum budget in dollars
      - reset_duration: string, required. Reset duration (e.g., "30s", "5m", "1h", "1d", "1w", "1M", "1Q")
      - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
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
