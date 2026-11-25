---
title: "CodeBurn Desktop Implementation Plan: Task 1a — CLI spend --format flow-json (model×project matrix) · Codex 5.6-high"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop Implementation Plan: Task 1a — CLI spend --format flow-json (model×project matrix) · Codex 5.6-high."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-4.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-6.md
---

# CodeBurn Desktop Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop Implementation Plan: Task 1a — CLI spend --format flow-json (model×project matrix) · Codex 5.6-high.

## Task 1a — CLI spend --format flow-json (model×project matrix) · Codex 5.6-high

Files: Create src/spend-flow.ts; Modify src/main.ts (register spend command); Test tests/spend-flow.test.ts.

Interfaces — Produces:
```ts
// src/spend-flow.ts
export type SpendFlowNode = { id: string; label: string; cost: number }   // models on left, projects on right
export type SpendFlowLink = { model: string; project: string; cost: number }
export type SpendFlow = { period: { label: string; start: string; end: string }
  models: SpendFlowNode[]; projects: SpendFlowNode[]; links: SpendFlowLink[] }
export async function computeSpendFlow(range: DateRange, provider: string): Promise<SpendFlow>
```
Build by iterating parseAllSessions(range, provider) → each ProjectSummary.project → each session.modelBreakdown[model].costUSD, accumulating a Map<project, Map<model, cost>> (uncapped; mirror src/usage-aggregator.ts:34-40 but keyed by project×model). Sort nodes by cost desc; optionally roll models/projects beyond top-N into an "other" node (keep top 8 each, rest → other, so the Sankey stays legible — log/emit the rollup, don't silently drop).

Steps:
- [ ] 1. Failing test: fixture with 2 projects × 3 models of known costs → computeSpendFlow returns links summing to each model's and project's total; totals equal sum(all sessions costUSD). Red.
- [ ] 2. Implement computeSpendFlow. Green.
- [ ] 3. Register program.command('spend').option('--format <f>','flow-json'|... ).option('-p,--period').option('--provider').option('--from/--to') → prints JSON.stringify(await computeSpendFlow(range, provider)). Follow the exact option/assertFormat pattern of the yield command (src/main.ts:1526).
- [ ] 4. Test the command wiring (invoke handler, assert JSON parses to SpendFlow). Green. Commit.

Acceptance (Fable review): codeburn spend --format flow-json --period 30days prints valid SpendFlow; link costs reconcile to model and project totals; top-N rollup labeled; vitest green; no change to any existing command's output.

## Task 1b — devices / share --format json · Codex 5.6-high

Files: Modify src/main.ts (devices, share commands), add thin serializers in src/sharing/ as needed; Test tests/devices-json.test.ts.

Interfaces — Produces (reuse existing types; just serialize):
- codeburn devices --format json → CombinedUsage (src/menubar-json.ts:99) via existing pullDevices()/summarizeDeviceUsage().
- codeburn share status --format json → ShareStatus (src/sharing/share-controller.ts:139): { sharing, name, port, always, peers, pending: {id,name,code}[] }. (Add a status action to the share command if absent; read-only.)
- codeburn identity --format json (or devices --format json include an identity field) → Identity public subset { name, fingerprint } (src/sharing/identity.ts).
- Discovered-nearby: codeburn devices scan --format json → { found: {name,host,port,fingerprint,code,paired}[] } (mirror /api/devices/scan, src/web-dashboard.ts:235).

Match the HTTP shapes in src/web-dashboard.ts exactly so the app and web dashboard agree. Read-only — pairing/approve/pull *mutations* are out of scope for M1 (the Settings section renders these as disabled/"M2" affordances).

Steps:
- [ ] 1. Failing test: devices --format json with no paired devices returns CombinedUsage with perDevice:[<local>]. Red.
- [ ] 2. Add --format json branches (assertFormat(['text','json'])) to devices (+ scan action) and share status; wire identity. Green.
- [ ] 3. Test each returns the documented shape. Commit.

Acceptance (Fable review): the four read commands print JSON matching the /api/* reference shapes; text output unchanged when --format omitted; vitest green.
