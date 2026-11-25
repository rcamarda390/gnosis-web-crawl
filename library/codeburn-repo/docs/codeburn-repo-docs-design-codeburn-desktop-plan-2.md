---
title: "CodeBurn Desktop Implementation Plan: CLI data contract (what main spawns)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop Implementation Plan: CLI data contract (what main spawns)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-3.md
---

# CodeBurn Desktop Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop Implementation Plan: CLI data contract (what main spawns).

## CLI data contract (what main spawns)

| Need | Command (argv) | Payload type | Source | New? |
|---|---|---|---|---|
| Overview + Spend bars | codeburn status --format menubar-json --period <p> [--provider <x>] | MenubarPayload | src/menubar-json.ts:80 | existing |
| Plans pacing | codeburn status --format json --period <p> | JSON incl. plan summaries (PlanUsage) | src/plan-usage.ts:110, wired src/main.ts:773 | existing |
| Models table | codeburn models --format json --period <p> [--provider <x>] [--by-task] | ModelReportRow[] | src/models-report.ts:9,551 | existing |
| Optimize reverts/abandoned | codeburn yield --format json --period <p> | YieldJsonReport | src/yield.ts:247 | existing |
| Spend Sankey (model×project) | codeburn spend --format flow-json --period <p> [--provider <x>] | SpendFlow (T1a) | new — src/spend-flow.ts | T1a |
| Settings/Devices | codeburn devices --format json --period <p> / codeburn share status --format json | CombinedUsage / ShareStatus / Identity / scan list | src/menubar-json.ts:99, src/sharing/* | T1b |

<p> ∈ today | week | 30days | month | all (wireframe "Today/7D/30D/Month/6M/Custom" maps to these; 6M/Custom use --from/--to).

Types to mirror verbatim into app/renderer/lib/types.ts (copy from the cited files — do not invent):
- MenubarPayload, DailyHistoryEntry, DailyModelBreakdown, CombinedUsage, DeviceSummary — src/menubar-json.ts.
- ModelReportRow — src/models-report.ts:9.
- YieldJsonReport — src/yield.ts:247.
- PlanUsage — src/plan-usage.ts (only the fields the Plans section renders: plan, periodStart, periodEnd, spentApiEquivalentUsd, budgetUsd, percentUsed, status, projectedMonthUsd, daysUntilReset).
- SpendFlow, ShareStatus, Identity, scan entry — defined by T1a/T1b below.

## IPC surface (preload contextBridge)

app/electron/preload.ts exposes exactly this on window.codeburn; app/renderer/lib/ipc.ts wraps it 1:1 with the mirrored types:

```ts
export interface CodeburnBridge {
  getOverview(period: Period, provider: string): Promise<MenubarPayload>   // status --format menubar-json
  getPlans(period: Period): Promise<StatusJson>                            // status --format json (plan summaries)
  getModels(period: Period, provider: string, byTask: boolean): Promise<ModelReportRow[]>
  getYield(period: Period): Promise<YieldJsonReport>
  getSpendFlow(period: Period, provider: string): Promise<SpendFlow>       // T1a
  getDevices(period: Period): Promise<CombinedUsage>                       // T1b
  getShareStatus(): Promise<ShareStatus>                                   // T1b
  getIdentity(): Promise<Identity>                                         // T1b
  cliStatus(): Promise<{ found: boolean; path: string | null; error?: string }>
}
export type Period = 'today' | 'week' | '30days' | 'month' | 'all'
```

Each method rejects with a structured CliError { kind: 'not-found' | 'nonzero' | 'bad-json' | 'timeout'; message: string } so sections can render the right empty/permission state. Channel names: codeburn:getOverview, etc. (one per method).

## Section → data map (for the six section tasks)

| Section (wireframe <section>) | Bridge call(s) |
|---|---|
| 01 Overview | getOverview |
| 02 Spend | getOverview (bars, projects) + getSpendFlow (Sankey) |
| 03 Optimize | getOverview (optimize waste) + getYield (reverts/abandoned) |
| 04 Models | getModels |
| 05 Plans | getPlans |
| 06 Settings/Devices | getIdentity + getDevices + getShareStatus |
