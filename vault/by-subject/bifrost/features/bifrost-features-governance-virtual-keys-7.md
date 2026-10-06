---
title: "Virtual Keys: Budget Overrides"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual Keys: Budget Overrides."
relates_to: ["bifrost-features-governance-virtual-keys", "bifrost-features-governance-virtual-keys-6", "bifrost-features-governance-virtual-keys-8"]
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual Keys: Budget Overrides.

## Budget Overrides

Budget overrides add temporary spending capacity to an existing virtual-key budget without changing its base limit, current usage, or reset schedule. While an override is active, Bifrost calculates the effective limit as:

```text theme={null}
Effective limit = Base budget + Override amount
```

For example, adding a `$100` override to a `$1,000` budget raises its effective limit to `$1,100`.

1. Go to **Virtual Keys**, open a virtual key, and scroll to **Budget Information**.
2. Click **Add override** on the budget you want to increase.

<img src="https://mintcdn.com/bifrost/_xeDbGMBL5spNcUA/media/vk-budget-override-add-override.png?fit=max&auto=format&n=_xeDbGMBL5spNcUA&q=85&s=0a70f91eee5657d99b1d67b6e6807f71" alt="Add a virtual-key budget override" width="3478" height="2249" data-path="media/vk-budget-override-add-override.png" />

3. Enter the **Additional budget**, then choose a duration:
   * **For a number of reset cycles**: Enter one or more cycles. The current cycle counts as the first cycle, and the dialog shows the date and time until which the override is expected to remain valid.
   * **Until removed**: Keep the override active across resets until it is removed manually.

<img src="https://mintcdn.com/bifrost/_xeDbGMBL5spNcUA/media/vk-budget-override-add-override-dialog.png?fit=max&auto=format&n=_xeDbGMBL5spNcUA&q=85&s=3102045caff006cf2cae63cec6ef05d6" alt="Configure the budget override amount and duration" width="1346" height="1364" data-path="media/vk-budget-override-add-override-dialog.png" />

4. Click **Add override**. The budget card displays the effective limit, its base and override amounts, and either the remaining reset cycles or **until removed**.

## Budget Overrides (cont. 1)

<img src="https://mintcdn.com/bifrost/_xeDbGMBL5spNcUA/media/vk-override-budget-overriden-budget-view.png?fit=max&auto=format&n=_xeDbGMBL5spNcUA&q=85&s=390c32d09c64f3cf557e101c95248542" alt="Virtual-key budget with an active override" width="1989" height="2133" data-path="media/vk-override-budget-overriden-budget-view.png" />

To change or remove an active override, click **Edit override** on the budget card.

<Note>
  Overrides are available after a budget has been created. Budgets inherited from an enterprise [access profile](/enterprise/access-profiles) must be overridden from that access profile instead of from the virtual key.
</Note>

#### Managing overrides via API

Two endpoints manage the override on a single virtual-key budget. Both take the virtual key ID and the ID of a budget that key owns, and both return the persisted budget alongside its `effective_max_limit`.

Grant extra spend for a fixed number of reset cycles:

```bash theme={null}
curl -X PUT http://localhost:8080/api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100.0,
    "mode": "cycles",
    "cycles": 2
  }'
```

The current cycle counts as the first, so `"cycles": 2` covers the rest of this window plus the next one. Use `"mode": "forever"` (with no `cycles`) to keep the override active until it is removed:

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
