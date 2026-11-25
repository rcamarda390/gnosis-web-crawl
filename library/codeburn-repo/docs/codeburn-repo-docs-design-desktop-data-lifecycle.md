---
title: "Desktop data lifecycle"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/desktop-data-lifecycle.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Desktop data lifecycle."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-desktop-data-lifecycle-2.md
---

# Desktop data lifecycle

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/desktop-data-lifecycle.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Desktop data lifecycle.

Status: implementation contract for the quality/performance epic. This document
describes product behavior; it does not change the meaning of CodeBurn totals.

## User contract

CodeBurn is useful before historical classification is complete. On every launch:

1. Paint the last exact snapshot for the selected view immediately, when one
   exists for the same period, provider, range, configuration and calendar
   boundary.
2. Revalidate that snapshot in the background. Do not replace usable content
   with a skeleton while refreshing.
3. On a true first run, make Today the first useful result. Continue historical
   work in this order: Today, 7 days, 30 days, month, 6 months, lifetime.
4. Warm the first-click reports for the selected period only, once, and only
   while the window is visible. Interactive requests always run ahead of that
   queue, and a finished warm is kept across poll cycles rather than redone.
5. Stop polling while the window is hidden, and catch up immediately when it
   comes back. Only the headline runs at the live cadence: act report refreshes
   every 10 minutes, yield every 5, and the optimize scan at most once a day
   per query scope, shown with the time it was computed. On battery the live
   interval doubles.

Historical results are durable. A renderer restart is not a cache miss. Today
and Month snapshot identities include the local calendar boundary, so yesterday's
answer is never painted beneath today's label. Custom ranges are exact-keyed.

## Visible states and copy

| State | Content | Status copy |
| --- | --- | --- |
| Exact snapshot, refreshing | Keep the full snapshot visible | No banner: the hairline under the top bar lights and the icon beside refreshed Ns ago spins |
| Progressive first index | Show the exact indexed subset | Indexing history · X/Y files · You can keep using CodeBurn; totals update as indexing completes. |
| Source refresh failed | Keep indexed content visible | Some sources could not be refreshed. Showing indexed data; recent activity may be missing. |
| First run, no usable subset yet | Skeleton for that destination only | Specific work copy such as Scanning sessions… |
| Refresh failed after success | Keep last-good content | Existing stale/error affordance beside the content |

X/X is not indexing progress. A stale payload and an active progressive index
are different states even when both carry hydration.complete = false.

## Snapshot custody

Renderer snapshots contain report output only, never credentials. They are:

- versioned and generation-invalidated after pricing, currency, alias or plan
  mutations;
- synchronously compressed before browser storage;
- bounded per entry and by a least-recently-written eviction cap;
- treated as stale-while-revalidate after every renderer restart;
- cleared when the snapshot generation is invalidated.

The compact Overview headline remains a separate fallback. It must never be
written under a newly selected period until that exact period resolves.
