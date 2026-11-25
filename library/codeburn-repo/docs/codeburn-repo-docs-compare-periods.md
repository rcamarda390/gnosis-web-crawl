---
title: "Compare periods"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/compare-periods.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Compare periods."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-compare-periods-2.md
---

# Compare periods

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/compare-periods.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Compare periods.

Compare two date ranges side by side and see exactly what drove the change in
usage and cost. CodeBurn computes every difference deterministically as
B − A: A is the *reference* period, B is the *analyzed* one.

## Where to find it

- Overview → "Compare periods" card → Compare →, or
- the Compare periods item in the sidebar (shortcut 9).

The classic model-vs-model comparison in Compare is unchanged; period
comparison is its own screen.

## Choosing the two ranges

- Last 7 vs prior 7 (default): B is the last seven *complete* calendar
  days (today is never complete), A is the seven before that.
- Custom: pick A and B independently from the calendar controls. Dates are
  local calendar days (the same YYYY-MM-DD convention every other CodeBurn
  range uses). ⇄ Swap exchanges A and B.

The header always shows how many days each range spans, whether the durations
differ, and whether the ranges overlap (overlapping days count on both
sides). Your selection is remembered when you leave the screen and come back.

## Reading the report

Summary — one sentence built from the report numbers (how much B cost
against A, and whether sessions and cost per call moved together), then three
tiles: total cost, cost per 100 calls and sessions, each with its absolute and
relative change.

Cost per day, both ranges side by side — paired bars per day index, A in
the bar color and B in the accent color. Each pair is one day of A beside the
same-numbered day of B, so the two series line up by index, not by date; the
axis reads "Day 1" to "Day N", and hovering a day shows both sides' dates and
costs. The
per-day cost comes from the same sliced session trees as the totals (daily.A
/ daily.B in the JSON).

What changed, biggest movers — the five largest movers, by project or by
model, with a link to expand to the full list. Everything below lives in the
folded All metrics and What is counted sections.

Totals (under All metrics) — API-equivalent cost, calls, sessions, every token component, and
estimated-price cost, each with its absolute (B − A) and relative difference.
Where a percentage is undefined (the A component is zero) the cell shows —
rather than an invented number. API-equivalent cost is what the same usage
would have cost at API rates; it is not a subscription invoice.

Normalized (under All metrics) — the same difference per calendar day and per 100 API calls.
The denominators are printed under the table (A and B use *their own* day and
call counts). A zero or unknown denominator renders as —, never as zero.

The movers table lists the largest increases and decreases in each dimension,
sorted by absolute movement. The two lenses are two
*perspectives on the same global difference*; each complete lens alone sums to
the total difference. Never add the lenses together.
