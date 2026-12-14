---
title: "Budget and Limits: Calendar-aligned budgets"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/budget-and-limits.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Budget and Limits: Calendar-aligned budgets."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-2.md
  - by-subject/bifrost/features/bifrost-features-governance-budget-and-limits-4.md
---

# Budget and Limits

> Source: https://docs.getbifrost.ai/features/governance/budget-and-limits.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Budget and Limits: Calendar-aligned budgets.

## Calendar-aligned budgets

By default, a budget rolls: after reset_duration elapses since last_reset, usage resets. With calendar_aligned: true, the budget resets at the start of each calendar period in UTC instead (same instant for every customer of that configuration).

Supported reset_duration suffixes: only day (d), week (w), month (M), quarter (Q), and year (Y). Examples: 1d → midnight UTC each day; 1w → Monday 00:00 UTC each week; 1M → first day of each month; 1Q → first day of the fiscal quarter; 1Y → January 1 each year. Only single-unit durations (1d, 1w, 1M, 1Q, 1Y) use calendar alignment. Multi-unit durations such as 7d, 2w, 3M, 2Q, and 2Y keep their full rolling duration, even when calendar_aligned is enabled. Sub-day durations (for example 1h, 30m) have no calendar boundary to snap to. Setting calendar_aligned alongside one is accepted rather than rejected, and simply has no effect: that window keeps resetting on its rolling schedule.

Calendar alignment applies to budgets on customers, teams, virtual keys, and per-provider-config budgets. calendar_aligned is an owner-level field, not a per-budget one: send it at the top level of the customer, team, virtual key, or provider-governance request body, on both POST (create) and PUT (update). Omitting it on a PUT leaves the current setting unchanged.

The flag applies to everything that owner resets, not to budgets alone. That owner's rate limits follow the same rule, so its token and request counters align too.

It sets the alignment mode, not a shared reset instant. An owner holds one window per budget plus one each for its token and request counters, and every one of them keeps its own reset_duration and its own last_reset. Each aligns to its own boundary: on an aligned owner, a 1M budget resets on the 1st while a 1d token limit resets at midnight. They do not reset together.

## Calendar-aligned budgets (cont. 1)

> [!NOTE]
>
> Alignment only applies to durations that have a calendar boundary: 1d, 1w, 1M, 1Q and 1Y. A sub-day window such as a 1h request limit stays on its rolling schedule even when its owner is aligned, and the flag changes nothing for it.

Turning calendar alignment on for an existing owner keeps its accumulated usage. Each open window is adopted onto the calendar grid instead of being reset: its start moves forward to the boundary it now follows, its usage carries over untouched, and its first aligned reset happens at the next boundary.

So a monthly budget with \$42 of spend, aligned on 5 February, keeps the \$42 and resets on 1 March. Nothing is cleared at the switch, and nothing is forgiven.

Two details follow from each window being adopted on its own terms:

* Windows do not move together. A 1M budget adopts the month boundary while a 1d counter beside it adopts midnight.
* Sub-day windows are not adopted at all, because they have no boundary to adopt. A 1h counter keeps its rolling schedule, as described above.

> [!NOTE]
>
> The boundary only ever moves forward. A window that already opened after its most recent boundary is current, so it is left exactly as it is. This forward-only rule is what keeps every node in a cluster agreeing on which window is open.
