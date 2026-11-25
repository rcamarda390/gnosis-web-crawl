---
title: "CodeBurn Desktop — Design Spec: 4. Data contract (the menubar pattern, generalized)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop — Design Spec: 4. Data contract (the menubar pattern, generalized)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-3.md
---

# CodeBurn Desktop — Design Spec

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop — Design Spec: 4. Data contract (the menubar pattern, generalized).

## 4. Data contract (the menubar pattern, generalized)

The app spawns the CLI per section and decodes JSON. Aggregation is 100% CLI-side.

| Section | CLI invocation | Payload | Exists today? |
|---|---|---|---|
| Overview | codeburn status --format menubar-json --period 30days [--provider X] | MenubarPayload (src/menubar-json.ts) | ✅ |
| Spend (bars, projects) | same MenubarPayload (current.topProjects, history.daily) | — | ✅ (⚠ per-model-per-day may need history.daily enrichment) |
| Spend (Sankey model→project) | new codeburn spend --format flow-json (or extend menubar payload) | model×project cost matrix | ⚠ new emitter |
| Optimize (waste) | MenubarPayload.optimize | findings | ✅ |
| Optimize (reverts/abandoned) | new codeburn yield --json | shipped-vs-reverted, abandoned sessions | ⚠ new emitter |
| Models | codeburn models --json | per-model table (calls/input/output/cache/cost/saved) | ✅ |
| Plans | new codeburn plan --json (list plans + usage vs cycle) | plans + progress | ⚠ new emitter (data exists in src/config.ts; needs JSON shape) |
| Settings/Devices | codeburn devices --json / codeburn share status --json (or the origin/main /api/devices,/api/share/status handlers as reference) | this device, discovered, paired | ✅ commands exist on main; ⚠ confirm/​add --json |

Rule: every ⚠ becomes its own CLI-side task in src/ (TypeScript). The renderer never invents data;
if an emitter isn't ready, its section shows the wireframe's honest loading/empty state, not fake numbers.

renderer/lib/types.ts mirrors each payload as a hand-kept TS type (same convention dash/ uses — no
shared type package). Where a menubar payload type already exists in src/menubar-json.ts, copy it.

## 5. Styling

Port the wireframe's hand-written CSS verbatim into renderer/styles/indigo.css:
- token block (--pg / --panel / --blue / --purple / --lav / --cyan / --grad / --grad-bar / …);
- component classes (`.win / .sb / .ni / .bar / .panel / .phead / .stat / .plot / .bars / .sbars /
  .li / .track / .seg / .pop / .btn / .rail / .mini / …`).

Each wireframe section (<section> blocks in the HTML) maps near-directly to a React component. Shared
repeating structures (.panel, .stat, capsule chart, stacked bars, the Sankey SVG, list rows, plan
tracks) get extracted into renderer/components/ so the six sections compose them rather than duplicate
markup. This keeps the approved look exactly while giving each section a clean, independently-testable
boundary. Not rebuilding in Tailwind — that would risk drift from the approved design and cost time.

Light theme is a follow-up (wireframe notes a light ladder using the same tokens); ship dark first.
