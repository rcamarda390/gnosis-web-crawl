---
title: "Governance: GET /api/teams: responses (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/teams: responses (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-91.md
  - by-subject/bifrost-api/general/bifrost-api-governance-93.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/teams: responses (cont. 4).

## GET /api/teams: responses (cont. 4)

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
- total: integer, required
- page: integer, required
- limit: integer, required

Response 500: Internal server error. Schema: BifrostError

## POST /api/teams

Create team (deprecated path)

Creates a new team.

Operation ID: createTeamLegacy. Auth: ManagementBearerAuth or BasicAuth. Deprecated.

## POST /api/teams: request body

Required: yes.

Content type: application/json. Schema: CreateTeamRequest
Create team request

- name: string, required
- customer_id: string
- budgets: array of CreateBudgetRequest. Budgets to create for this team; reset durations must be unique
  - id: string. Updates only. ID of an existing budget on this entity to update in place; an ID that belongs to another entity is rejected with 400. When omitted, an existing budget is matched by reset_duration.
  - max_limit: number, required
  - reset_duration: string, required
  - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
    - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
- rate_limit: CreateRateLimitRequest. Create rate limit request
  - token_max_limit: integer (int64)
  - token_reset_duration: string
  - request_max_limit: integer (int64)
  - request_reset_duration: string
- calendar_aligned: boolean. Team-wide setting that snaps all team budget and rate-limit resets to calendar boundaries.. Default: false

## POST /api/teams: responses

Response 200: Team created successfully

Content type: application/json. Schema: TeamResponse
Team operation response
