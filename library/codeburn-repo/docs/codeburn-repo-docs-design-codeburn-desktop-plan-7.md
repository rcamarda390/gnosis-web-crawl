---
title: "CodeBurn Desktop Implementation Plan: Task 8 — Integration + states + docs · Opus 4.8"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop Implementation Plan: Task 8 — Integration + states + docs · Opus 4.8."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-6.md
---

# CodeBurn Desktop Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop Implementation Plan: Task 8 — Integration + states + docs · Opus 4.8.

## Task 8 — Integration + states + docs · Opus 4.8

Files: Modify app/electron/main.ts (wire 30s refresh to all sections), app/renderer/App.tsx (period/provider propagation, manual refresh), add app/renderer/sections/States.tsx (the wireframe "07 States & trust" mini-cards) if surfacing globally; Create app/README.md.

Steps:
- [ ] 1. Propagate period/provider from TopBar into every section's usePolled deps so changing them re-polls all visible data.
- [ ] 2. Wire the main-process 30s timer to trigger renderer refetch (event → usePolled revalidate); add manual "refresh" (⌘R / footer "refreshed Ns ago").
- [ ] 3. End-to-end empty/permission/loading states: CLI-not-found → first-run; per-provider permission-denied (nonzero exit mentioning a provider) → the wireframe "permission denied — grant Full Disk Access" mini; empty range → empty state.
- [ ] 4. README.md: how to run (npm --prefix app install && npm --prefix app run dev), the CLI dependency, the data contract, and the M2 backlog (packaging, mutations, compare sheet, light theme).
- [ ] 5. Full smoke against real local data across all six sections + period/provider switching. Commit.

Acceptance (Fable review): all six sections populate from real CLI data; period/provider switching re-polls; 30s auto-refresh works; every honest state reachable; README accurate; tsc --noEmit + vitest green across app/ and src/.

## Dependency order

```
T0 (scaffold) ─┬─> T2 Overview      T1a ──> T3 Spend
               ├─> T4 Optimize      T1b ──> T7 Settings
               ├─> T5 Models
               ├─> T6 Plans
               └─> (all) ──> T8 Integration
T1a, T1b run in parallel with T0 (no dependency on app/).
```
T0 must land before any section. T3 needs T1a; T7 needs T1b (until then they mock the typed payload). T8 last.

## Self-Review

- Spec coverage: §3 architecture → T0; §4 data table → contract table + T1a/T1b (spec's "yield/plan new emitters" corrected to existing commands); §5 CSS port → T0 step 1; §6 all six sections + states → T2–T8; §7 decomposition → tasks with the same model assignments; §8 M1 scope (runs, no packaging) → Global Constraints + T8. No spec requirement is unmapped.
- Placeholder scan: the "M2" affordances (compare sheet, pairing mutations, add-plan) are explicit deferrals with a home in the README backlog, not vague TODOs. Every task has concrete files, types, and acceptance.
- Type consistency: one CodeburnBridge + one Period union used everywhere; payload types are copied from cited src/ files, not re-declared; getSpendFlow→SpendFlow (T1a) and getDevices→CombinedUsage/getShareStatus→ShareStatus (T1b) names match between contract, IPC surface, and tasks.

## Execution Handoff

Per the user's directive: subagent-driven — Fable dispatches a fresh implementer per task (Opus 4.8 primary, Codex 5.6-high for T1a/T1b/T3/T5/T7), reviews each return before it counts as done. T0 + T1a + T1b start first (T1s parallel to T0); sections fan out once T0 lands.
