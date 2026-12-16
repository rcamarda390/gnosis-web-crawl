---
title: "Governance: POST /api/governance/customers: request body"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: POST /api/governance/customers: request body."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-4.md
  - by-subject/bifrost-api/general/bifrost-api-governance-6.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: POST /api/governance/customers: request body.

## POST /api/governance/customers: request body

Required: yes.

Content type: application/json. Schema: CreateCustomerRequest
Create customer request

- name: string, required
- budgets: array of CreateBudgetRequest. Budgets to create for this customer; reset durations must be unique. Cannot be combined with the deprecated budget.
  - id: string. Updates only. ID of an existing budget on this entity to update in place; an ID that belongs to another entity is rejected with 400. When omitted, an existing budget is matched by reset_duration.
  - max_limit: number, required
  - reset_duration: string, required
  - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
    - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
- budget: CreateBudgetRequest. Create budget request
  - (fields of CreateBudgetRequest listed above)
- rate_limit: CreateRateLimitRequest. Create rate limit request
  - token_max_limit: integer (int64)
  - token_reset_duration: string
  - request_max_limit: integer (int64)
  - request_reset_duration: string
- calendar_aligned: boolean. Snap all customer budget and rate-limit resets to calendar boundaries.. Default: false

## POST /api/governance/customers: responses

Response 200: Customer created successfully

Content type: application/json. Schema: CustomerResponse
Customer operation response

## POST /api/governance/customers: responses (cont. 1)

- message: string
- customer: Customer. Customer configuration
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
