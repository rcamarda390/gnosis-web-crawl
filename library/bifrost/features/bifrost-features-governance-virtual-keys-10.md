---
title: "Virtual Keys: Budget Overrides"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Budget Overrides."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-9.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-11.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Budget Overrides.

## Budget Overrides

Budget overrides add temporary spending capacity to an existing virtual-key budget without changing its base limit, current usage, or reset schedule. While an override is active, Bifrost calculates the effective limit as:

```text theme={null}
Effective limit = Base budget + Override amount
```

For example, adding a $100 override to a $1,000 budget raises its effective limit to $1,100.

1. Go to Virtual Keys, open a virtual key, and scroll to Budget Information.
2. Click Add override on the budget you want to increase.

Add a virtual-key budget override

3. Enter the Additional budget, then choose a duration:
   * For a number of reset cycles: Enter one or more cycles. The current cycle counts as the first cycle, and the dialog shows the date and time until which the override is expected to remain valid.
   * Until removed: Keep the override active across resets until it is removed manually.

Configure the budget override amount and duration

4. Click Add override. The budget card displays the effective limit, its base and override amounts, and either the remaining reset cycles or until removed.

Virtual-key budget with an active override

To change or remove an active override, click Edit override on the budget card.

> [!NOTE]
>
> Overrides are available after a budget has been created. Budgets inherited from an enterprise [access profile](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) must be overridden from that access profile instead of from the virtual key.

#### Managing overrides via API

Two endpoints manage the override on a single virtual-key budget. Both take the virtual key ID and the ID of a budget that key owns, and both return the persisted budget alongside its effective_max_limit.

Grant extra spend for a fixed number of reset cycles:

## Budget Overrides (cont. 1)

```bash theme={null}
curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100.0,
    "mode": "cycles",
    "cycles": 2
  }'
```

The current cycle counts as the first, so "cycles": 2 covers the rest of this window plus the next one. Use "mode": "forever" (with no cycles) to keep the override active until it is removed:

```bash theme={null}
curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100.0,
    "mode": "forever"
  }'
```

```json Response theme={null}
{
  "budget": {
    "id": "budget-vk-alpha",
    "max_limit": 1000.0,
    "reset_duration": "1M",
    "current_usage": 240.5,
    "override_amount": 100.0,
    "override_mode": "forever",
    "last_reset": "2025-01-01T00:00:00Z"
  },
  "effective_max_limit": 1100.0
}
```

A PUT always replaces the existing override rather than adding to it, so re-sending an override with a new amount or mode is the way to change one. Remove it with a DELETE, which restores enforcement against the base max_limit:

```bash theme={null}
curl -X DELETE http://localhost:8080/api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override
```

Notes on behavior:

* The override never changes max_limit, current_usage, or the reset schedule — only the limit that usage is enforced against.
* amount must be greater than 0. In cycles mode, cycles must be greater than 0; in forever mode it must be omitted.
* A finite grant is anchored to the budget's current reset window, so remaining cycles are derived from that grant on every reset. Each node in a cluster computes the same count, and a config reload cannot hand back a cycle that was already spent.
* A cycles override clears itself once every granted window has closed; DELETE clears one at any time and cannot be undone.

## Budget Overrides (cont. 2)

For the full request and response schema, see [Set virtual key budget override](https://docs.getbifrost.ai/api-reference/governance/set-virtual-key-budget-override.md) and [Remove virtual key budget override](https://docs.getbifrost.ai/api-reference/governance/remove-virtual-key-budget-override.md) in the API Reference.
