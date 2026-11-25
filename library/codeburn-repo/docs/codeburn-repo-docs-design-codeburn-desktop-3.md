---
title: "CodeBurn Desktop — Design Spec: 6. Section specs (what each renders)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop — Design Spec: 6. Section specs (what each renders)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-4.md
---

# CodeBurn Desktop — Design Spec

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop — Design Spec: 6. Section specs (what each renders).

## 6. Section specs (what each renders)

1. Overview — 4 stat cards (Today, Month-to-date, Projected month, Waste found), the daily-spend
   capsule chart (30 bars, gradient+glow on peak), "Most expensive sessions" list. Source: MenubarPayload
   (current, history.daily, topSessions, optimize.savingsUSD); projected month computed from history.
2. Spend — lens tabs (Projects/Activity/Tools/MCP/Subagents); stacked daily-by-model bars + "By project"
   list; the model→project Sankey signature. Sankey needs the new flow emitter.
3. Optimize — segment tabs (Waste / Reverts / Abandoned / Fixes) with dollar totals; ranked findings with
   evidence (mono) + copy-fix chips. Waste from optimize; reverts/abandoned from new yield --json.
4. Models — pricing table with per-model series dots (calls/input/output/cache/cost/saved), unpriced-row
   "add alias" affordance, Compare mode. Source models --json.
5. Plans — vendor-cycle plan tracks (gradient fill; red past 100%), pace warnings as text. Source new
   plan --json.
6. Settings/Devices — settings rail (General/Providers/Aliases/Plans/Devices/Export/Privacy); Devices pane:
   this device, discovered-nearby (approve), paired list, "combine usage" toggle. Source devices/share JSON.
7. States & trust (cross-cutting) — per-provider empty/permission-denied/loading/provenance states, wired
   from CLI exit codes + partial payloads.

Window chrome (traffic lights, app mark, sidebar nav with ⌘1–⌘5 / ⌘,, period segmented control, provider
popover, ⌘K affordance, footer hints) is shared across all sections.

## 7. Task decomposition (for delegated implementation)

Fable orchestrates and reviews; implementers are Opus 4.8 (primary) and Codex 5.6-high (alternate).

- T0 — Scaffold (app/ Electron+Vite+React, main/preload/renderer, IPC bridge, indigo.css port,
  shared components/, window chrome + sidebar nav, codeburn path resolution + one working IPC call).
  → Opus 4.8. Blocks all section work.
- T1 — CLI JSON emitters in src/ (TypeScript): spend … flow-json (Sankey matrix), yield --json,
  plan --json, confirm/add devices/share … --json; unit tests in tests/. → Codex 5.6-high. Parallel with T0.
- T2 Overview, T3 Spend, T4 Optimize, T5 Models, T6 Plans, T7 Settings/Devices — one
  self-contained component + typed hook each. Split across Opus 4.8 + Codex 5.6-high. Each depends on T0;
  T3/T4/T6/T7 also depend on their T1 emitter (mock the typed payload until the emitter lands, then swap).
- T8 — Integration pass: 30s polling, refresh-on-action, error/empty/loading states end-to-end,
  README + npm run app:dev. → Opus 4.8.

Every returned unit comes back to Fable for review before it counts as done.

## 8. Milestones

- M1 (this effort): app runs via electron . (dev), all six sections rendering real CLI data (⚠ gaps
  filled by T1 emitters), dark theme, honest states. No packaging.
- M2 (follow-up): electron-builder packaging, code-sign + notarize, codeburn app launcher subcommand
  (mirroring codeburn menubar), auto-update, light theme.

## 9. Testing / verification

- CLI emitters (T1): vitest in tests/ against fixtures (the repo's established pattern).
- Renderer: component render tests for each section against typed mock payloads (Vitest + RTL; add to
  app/). Typecheck via tsc --noEmit.
- End-to-end smoke: launch electron . against real local session data; verify each section populates,
  period/provider switching re-polls, and CLI-missing → first-run state. Verified by Fable before sign-off.
