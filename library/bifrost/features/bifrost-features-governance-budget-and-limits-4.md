---
title: "Budget and Limits: Quarterly budgets and fiscal quarters"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits: Quarterly budgets and fiscal quarters."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-3.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-5.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits: Quarterly budgets and fiscal quarters.

## Quarterly budgets and fiscal quarters

A quarterly budget uses the same rule as a monthly one - it resets on the 1st of a month at 00:00 UTC - and only differs in *which* 1st. By default that is January, April, July and October. Set reset_config.quarter_start_month to move the fiscal year:

```json theme={null}
{
  "id": "quarterly-spend",
  "max_limit": 50000,
  "reset_duration": "1Q",
  "reset_config": { "quarter_start_month": 4 }
}
```

With April as the start, the quarters are Q1 Apr-Jun · Q2 Jul-Sep · Q3 Oct-Dec · Q4 Jan-Mar.

> [!NOTE]
>
> Quarter boundaries repeat every three months, so quarter_start_month only changes reset dates modulo 3. January, April, July and October all reset on the same days - which covers the UK and India (April), the US federal year (October) and Australia (July). For those, the setting changes only which quarter is labelled Q1, not when the budget resets. The eight other months genuinely move the boundaries: February, for example, gives Feb-Apr / May-Jul / Aug-Oct / Nov-Jan.

reset_config is valid only on a quarterly reset_duration; the API rejects it on any other window rather than storing a setting that would do nothing. A quarterly budget that is not calendar-aligned ignores the fiscal calendar entirely and rolls on a 90-day window anchored to its creation time.

Changing quarter_start_month on a live calendar-aligned budget takes effect on the next reset tick rather than instantly. The new definition is stored immediately, which moves where the current window starts; if that boundary has moved forward, the budget reads as due and resets shortly after, zeroing usage. That is the honest outcome - under the new calendar the current quarter genuinely began on a later date.

## Resetting budget usage

Changing a budget's amount or reset frequency does not clear the spend already recorded against it. To
clear it, send reset_budget_usage: true on the update request. The UI asks before saving whenever a
budget's configuration changed, offering Preserve Usage or Reset Usage.

```json theme={null}
{
  "budgets": [{ "max_limit": 5000, "reset_duration": "1M" }],
  "reset_budget_usage": true
}
```

Supported on virtual keys, teams, customers, model limits, and provider governance.

> [!NOTE]
>
> The reset clears usage only. The reset window keeps its existing start and end, because last_reset
> only ever advances and never moves as a side effect of a configuration write. That rule is what keeps
> every node in a cluster agreeing on which window is currently open. The normal scheduled reset is
> unaffected and still advances last_reset when the window closes, so a manually cleared budget resets
> again at its usual boundary rather than starting a fresh window from the moment you cleared it.

## Budget overrides

A budget can carry a temporary override that adds spending capacity on top of its configured limit without touching the base limit, current usage, or reset schedule. While an override is active, enforcement uses:

```text theme={null}
Effective limit = max_limit + override_amount
```

An override lasts either for a fixed number of reset cycles (the current cycle counts as the first) or until it is explicitly removed. Manage it from the virtual key's Budget Information panel, or through PUT/DELETE on /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override — see [Budget Overrides](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) for the UI walkthrough and API examples.
