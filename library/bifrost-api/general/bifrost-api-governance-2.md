---
title: "Governance: GET /api/governance/customers: parameters"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: GET /api/governance/customers: parameters."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-3.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: GET /api/governance/customers: parameters.

## GET /api/governance/customers: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| limit | query | no | integer | Page size, 0 to 100 (default 25). Values above 100 are clamped to 100 without an error, and 0 uses the default, so read limit back from the response. Page with offset until offset >= total_count. Default: 25 |
| offset | query | no | integer | Number of customers to skip Default: 0 |
| search | query | no | string | Case-insensitive substring match against the customer name |
| sort_by | query | no | string | Field to sort by. budget_used is the fullest budget's share of its limit plus any active override, budget_spent the most spent on one budget, budget_limit the largest limit with any active override, rate_limit_used the fuller of the token and request windows, and rate_limit_tokens / rate_limit_requests the tokens or requests used, and rate_limit_token_limit / rate_limit_request_limit the largest token or request limit. Usage sorts compare an access profile's limits when one governs the customer, and rows with nothing to compare come last in either order. Each row still shows the customer's own budgets and rate limit. One of: name, created_at, team_count, virtual_key_count, budget_used, budget_spent, budget_limit, rate_limit_used, rate_limit_tokens, rate_limit_requests, rate_limit_token_limit, rate_limit_request_limit |
| order | query | no | string | Sort direction One of: asc, desc |

## GET /api/governance/customers: responses

Response 200: Successful response

Content type: application/json. Schema: ListCustomersResponse
List customers response

## GET /api/governance/customers: responses (cont. 1)

- customers: array of Customer
  - id: string
  - name: string
  - budget_id: string
  - budget: Budget. Budget configuration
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
