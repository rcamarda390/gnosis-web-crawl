---
title: "Budget and Limits: Budget increase requests (Enterprise)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits: Budget increase requests (Enterprise)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-4.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-6.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits: Budget increase requests (Enterprise).

## Budget increase requests (Enterprise)

Users who hit a budget can request an override instead of waiting for an admin. A request has a budget, an amount, a duration (a number of cycles, or until removed) and a reason.

Approvers need VirtualKeys Update permission. They see pending requests in the approvals tab on the Home page, limited to keys and profiles in their data scope. Approved and denied requests move to their own tabs.

Before approving, an approver can change the amount, mode and cycles. Denying needs a note. A budget can have only one pending request. A second one returns 409.

#### When the budget already has an override

Approving adds the amount to the active override. That only works if both have the same lifetime. They differ when the modes differ, or when both run for cycles but have different numbers left. The approval card then describes the existing override and replaces Approve with two buttons:

| Button | override_strategy | Result |
| - | - | - |
| Replace override | replace | Removes the active override. The approved amount and duration apply on their own. |
| Add to it, keep \<duration> | add_keep_lifetime | Adds the amount to the active override and keeps its mode and remaining cycles. The request records the duration applied, not the one requested. |

To avoid the conflict, the request form locks the duration to the active override's lifetime and says the request adds to it. An override with no cycles left is spent and never locks the form.

To approve through the API, call POST /api/governance/budget-requests/{request_id}/approve. The body is optional. amount, mode and cycles default to the requested values.

```bash theme={null}
curl -X POST https://your-bifrost-gateway/api/governance/budget-requests/{request_id}/approve \
  -H "Authorization: Bearer $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{ "override_strategy": "add_keep_lifetime" }'
```

## Budget increase requests (Enterprise) (cont. 1)

| override_strategy | Behavior |
| - | - |
| empty or add | Adds to the active override. Returns 409 when the lifetimes differ. |
| replace | Replaces the active override. |
| add_keep_lifetime | Adds to the active override and keeps its lifetime. |
| anything else | Returns 400. |

Each request in the API response includes a budget snapshot with override_cycles_remaining, the active override's remaining cycles. It is omitted when the override lasts until removed or there is no active override. If the override is removed before approval, the approval also returns 409.

## Customer-scoped requests

> [!NOTE]
>
> Customer scoping is a Bifrost Enterprise feature. It applies to requests made with a team-attached virtual key when that team is linked to more than one customer.

In Enterprise deployments a team can be attached to multiple customers. By default, a request through a team's virtual key charges and enforces every customer the team belongs to. To attribute a single request to one specific customer, send a customer-scope header:

| Header | Description |
| - | - |
| x-bf-customer-id | The customer's ID. |
| x-bf-customer-name | The customer's display name (must be globally unique). |

When a scope header is present, only the named customer is charged, rate-limited, and recorded in that request's usage logs — the team's other customers are left untouched. The team's own budget, the virtual key budget, and provider-config limits are always enforced regardless of scope.

Resolution rules:

* x-bf-customer-id takes precedence over x-bf-customer-name when both are sent.
* Surrounding whitespace is trimmed, and the header name is case-insensitive (like all Bifrost headers).
* Send no customer-scope header to charge and enforce all of the team's customers (the default).
