---
title: "Compare periods: Reading the report (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/compare-periods.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Compare periods: Reading the report (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-compare-periods.md
---

# Compare periods

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/compare-periods.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Compare periods: Reading the report (cont. 1).

## Reading the report (cont. 1)

- A project or model that exists only in B is chipped new this period (no
  infinite percentage). One that exists only in A is not used this period.
- Click any row to inspect the sessions behind it: each session shows its cost
  in A and in B. A session that straddles the boundary appears once, with the
  part of its activity that falls inside each range — attribution follows each
  API call's own timestamp, not the session's start date.
- Open A / B in Sessions jumps to the Sessions screen scoped to that range
  and filtered to that contribution's project or model, so the drill-through
  lands on exactly the population the row describes.
- The Raw / Per day / Per 100 calls switch rescales the lens. Per-100-calls
  recomputes honestly: a period with zero calls has *no* cost per call (shown
  as —), and a period that spent more in total but less per call shows as a
  decrease.

What is counted — folded away at the foot of the screen; what the numbers
are made of:

- Pricing coverage per range, and any models with usage but no price data
  ("unknown", not zero).
- Aggregate history without session detail: when a day's session sources
  have aged off disk, its cost survives only in the durable daily history.
  Those days are listed here with their unexplained amount and are *not*
  folded into the totals or the lenses. The Totals card says so inline when
  either range has such a day, because on a machine with aged-off history the
  detail-only total can be far below what codeburn report shows for the same
  range (report and status read the durable daily history; compare-periods
  matches sessions, models and spend, which read session transcripts).

Every difference is a deterministic calculation over the full population of
both ranges (not a top-N sample). Nothing is AI-generated: a rise or drop can
always be traced from the totals to a lens row to the sessions behind it.

## CLI

The desktop feature is backed by the same engine the CLI exposes:

```bash
codeburn compare-periods --format json          # last 7 complete days vs prior 7
codeburn compare-periods --format json \
  --from-a 2026-03-01 --to-a 2026-03-07 \
  --from-b 2026-03-08 --to-b 2026-03-14
codeburn compare-periods --format sessions \
  --dimension project --key /work/my-app \
  --from-a 2026-03-01 --to-a 2026-03-07 \
  --from-b 2026-03-08 --to-b 2026-03-14
```

--provider, --project, and --exclude filter both ranges the same way
they filter every other command.
