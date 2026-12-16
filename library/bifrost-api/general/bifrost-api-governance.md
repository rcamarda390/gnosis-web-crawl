---
title: "Governance"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance-2.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance.

Virtual keys, teams, and customers management

Operations: 39.

## GET /api/governance/budgets

List budgets

Returns a list of all budgets.

Operation ID: listBudgets. Auth: ManagementBearerAuth or BasicAuth.

## GET /api/governance/budgets: responses

Response 200: Successful response

Content type: application/json. Schema: ListBudgetsResponse
List budgets response

## GET /api/governance/budgets: responses (cont. 1)

- budgets: array of Budget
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

## GET /api/governance/budgets: responses (cont. 2)

  - provider_config_id: integer. Provider config that owns this budget, when the budget is provider-config-scoped
  - config_hash: string or null, required
  - created_at: string (date-time), required
  - updated_at: string (date-time), required
- count: integer

Response 500: Internal server error. Schema: BifrostError

## GET /api/governance/customers

List customers

Returns a list of all customers.

Pagination: without limit, offset, search or sort_by, the response holds
every customer. Any of the four switches to the paged path: one page of at most 100
customers, 25 by default, ordered by sort_by when it is set and by created_at
ascending otherwise. A limit above 100 is clamped to 100 without an error. Page
with offset until offset >= total_count.

Operation ID: listCustomers. Auth: ManagementBearerAuth or BasicAuth.
