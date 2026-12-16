---
title: "Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 10)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 10)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-89.md
  - by-subject/bifrost-api/general/bifrost-api-governance-91.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 10).

## POST /api/governance/virtual-keys/{vk_id}/rotate: responses (cont. 10)

  - config_hash: string, required
  - created_by_user_id: string. User that created this virtual key, when available
  - created_at: string (date-time), required
  - updated_at: string (date-time), required

Response 404: Virtual key not found. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## GET /api/teams

List teams (deprecated path)

Legacy alias that lists teams one page at a time. page is 1-based and limit
defaults to 20 with a maximum of 100. Use /api/governance/teams for new
integrations.

Operation ID: listTeamsLegacy. Auth: ManagementBearerAuth or BasicAuth. Deprecated.

## GET /api/teams: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| page | query | no | integer | Legacy 1-based page number Default: 1 |
| limit | query | no | integer | Number of teams per page (max 100) Default: 20 |
| search | query | no | string | Search by team name |
| include | query | no | string | Set to business_unit to include business-unit associations One of: business_unit |

## GET /api/teams: responses

Response 200: Legacy paginated response

Content type: application/json. Schema: object

## GET /api/teams: responses (cont. 1)

- teams: array of Team, required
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
