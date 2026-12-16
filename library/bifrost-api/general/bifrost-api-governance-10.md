---
title: "Governance: PUT /api/governance/customers/{customer_id}"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Governance: PUT /api/governance/customers/{customer_id}."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-governance.md
  - by-subject/bifrost-api/general/bifrost-api-governance-9.md
  - by-subject/bifrost-api/general/bifrost-api-governance-11.md
---

# Governance

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#governance · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Governance: PUT /api/governance/customers/{customer_id}.

## PUT /api/governance/customers/{customer_id}

Update customer

Updates an existing customer.

Operation ID: updateCustomer. Auth: ManagementBearerAuth or BasicAuth.

## PUT /api/governance/customers/{customer_id}: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| customer_id | path | yes | string | Customer ID |

## PUT /api/governance/customers/{customer_id}: request body

Required: yes.

Content type: application/json. Schema: UpdateCustomerRequest
Update customer request

## PUT /api/governance/customers/{customer_id}: request body (cont. 1)

- name: string
- budgets: array of CreateBudgetRequest. Replacement set of budgets for this customer; reset durations must be unique. Omit to leave unchanged, send [] to remove all. Cannot be combined with the deprecated budget.
  - id: string. Updates only. ID of an existing budget on this entity to update in place; an ID that belongs to another entity is rejected with 400. When omitted, an existing budget is matched by reset_duration.
  - max_limit: number, required
  - reset_duration: string, required
  - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
    - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
- budget: UpdateBudgetRequest. Update budget request
  - max_limit: number
  - reset_duration: string
  - reset_config: object. Window settings the reset duration cannot express. Only valid when reset_duration is quarterly (1Q); the API rejects it on any other window.
    - quarter_start_month: integer. First month of Q1 as 1-12, so a fiscal year opening in April (4) gives Apr-Jun / Jul-Sep / Oct-Dec / Jan-Mar. Omitted means January. Quarter boundaries repeat every three months, so only the value modulo 3 changes the reset dates: January, April, July and October all reset on calendar quarters and differ only in which quarter is labelled Q1.
- rate_limit: UpdateRateLimitRequest. Update rate limit request
  - token_max_limit: integer (int64)
  - token_reset_duration: string
  - request_max_limit: integer (int64)
  - request_reset_duration: string

## PUT /api/governance/customers/{customer_id}: request body (cont. 2)

- calendar_aligned: boolean. Customer-wide calendar alignment for budget and rate-limit resets. Omit to leave unchanged.
- reset_budget_usage: boolean. When true, zeroes current usage on the budgets reconciled by this update. The reset window is left alone: last_reset only ever advances, and never as a side effect of a configuration write, so the current window keeps its existing start and end.

## PUT /api/governance/customers/{customer_id}: responses

Response 200: Customer updated successfully

Content type: application/json. Schema: CustomerResponse
Customer operation response
