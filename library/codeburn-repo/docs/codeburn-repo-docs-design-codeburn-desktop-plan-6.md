---
title: "CodeBurn Desktop Implementation Plan: Tasks 2–7 — the six sections"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop Implementation Plan: Tasks 2–7 — the six sections."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-5.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-7.md
---

# CodeBurn Desktop Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop Implementation Plan: Tasks 2–7 — the six sections.

## Tasks 2–7 — the six sections

Common structure for each section task:
- Files: Create app/renderer/sections/<Name>.tsx + <Name>.test.tsx; add section-specific components/ (e.g. CapsuleChart, StackedBars, Sankey, ListRow, Track) where the wireframe uses them.
- Consumes: the shared components/, styles/indigo.css, usePolled, and its bridge call(s) per the Section→data map.
- Method: port the matching wireframe <section>'s markup into React verbatim (same classes), replace static numbers with fields from the typed payload, drive loading/empty/error via the section's usePolled state.
- TDD per task: (1) render test with a typed mock payload asserting key cells appear (e.g. Overview shows current.cost as $X, top session titles render); (2) red; (3) implement; (4) green; (5) commit. Mocks use the real mirrored types so they can't drift.
- Acceptance (Fable review): pixel-faithful to the wireframe section; every rendered number traces to a payload field (no literals from the mock leaking as hardcodes); loading/empty/permission states present; tsc --noEmit + section tests green.

## Task 2 — Overview · Opus 4.8

4 stat cards (Today, Month-to-date +% vs pace, Projected month est, Waste found /wk), the 30-bar CapsuleChart (gradient+glow peak, plain-blue 2nd), "Most expensive sessions" list with model series dots. Data: getOverview; projected-month + %-vs-pace computed from history.daily (document the formula in-code). Build CapsuleChart, Stat, ListRow, mdot.

## Task 3 — Spend · Codex 5.6-high (depends on T1a)

Lens SegTabs (Projects/Activity/Tools/MCP/Subagents — Projects active; others render from payload arrays where present, else empty state). StackedBars daily-by-model from history.daily[].topModels (note the top-5/day cap; add an "other" bar only if data supports it), "By project" list, and the Sankey (getSpendFlow) as the SVG signature (ribbons inherit model series hue, fade to project side). Build StackedBars, Sankey.

## Task 4 — Optimize · Opus 4.8

Segment tabs with dollar totals (Waste / Reverts / Abandoned / Fixes). Waste findings from getOverview().optimize.topFindings (title, impact, savings) with evidence + copy-fix chips; Reverts/Abandoned from getYield() (summary.reverted, summary.abandoned, details[]). Series/mint dollar styling per wireframe.

## Task 5 — Models · Codex 5.6-high

Pricing table with per-model series dots (getModels): calls/input/output/cacheRead/cost/saved(savingsUSD); unpriced rows (credits/zero cost) show the "add alias" affordance; By-model / By-task SegTabs (byTask → re-fetch with --by-task); "Compare…" button is a visual affordance (M2 for the compare sheet). Build SeriesDot, table styles.

## Task 6 — Plans · Opus 4.8

Plan Tracks (gradient fill; switch to red gradient + show overage $ past 100%), pace line as text (amber "on pace to exceed", mint "on track") from getPlans() → per-plan PlanUsage (percentUsed, status, projectedMonthUsd, daysUntilReset, cycle periodStart/End). "Add plan…" is a visual affordance (mutation = M2). Build Track, plrow.

## Task 7 — Settings/Devices · Codex 5.6-high (depends on T1b)

Settings rail (General/Providers/Model aliases/Plans/Devices/Export/Privacy — Devices active). Devices pane: This device (getIdentity name + codeburn-mbp.local), Discovered nearby (getDevices/scan → approve button *disabled/M2*), Paired (getDevices → perDevice, cost/sessions; "Pull now"/visibility/combine toggles are visual, mutations M2). Build rail, tglon toggle. Read-only per Global Constraints.
