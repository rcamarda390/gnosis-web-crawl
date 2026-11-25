---
title: "CodeBurn Desktop — Design Spec"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop — Design Spec."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-2.md
---

# CodeBurn Desktop — Design Spec

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop — Design Spec.

Date: 2026-07-10
Branch: feat/desktop-app (cut from origin/main, v0.9.15)
Design reference: codeburn-desktop-wireframes.html (v6.1 "indigo instrument", repo root)
Status: Approved design → implementation planning

## 1. Summary

Build CodeBurn Desktop — a standalone, resizable native desktop application (Electron) that
renders the approved v6 "indigo instrument" wireframes. It is a first-class app in the vein of
Claude Desktop / the Codex app, distinct from:

- the dash/ web dashboard (React app served by codeburn web) — untouched, unrelated;
- the mac/ + gnome/ menubar apps — small tray popovers.

The desktop app is local-first: it never sends data anywhere, and it does not re-implement
usage analytics. All aggregation stays in the codeburn CLI; the app is a view layer that spawns
the CLI and renders its JSON — the same contract the menubar apps use today.

## 2. Goals / Non-goals

Goals
- A resizable window with six sections: Overview · Spend · Optimize · Models · Plans · Settings/Devices.
- Pixel-faithful to the approved wireframe (the wireframe CSS is the design system, ported verbatim).
- Data via the menubar contract: spawn codeburn … --json, decode, poll on a 30s timer + on demand.
- Reuse existing CLI JSON where it exists; add small new --json emitters where the wireframe needs
  data that the CLI doesn't expose yet. No faked/stubbed data in the renderer.

Non-goals (this milestone)
- Signed/notarized distributable (.dmg/.app/installer). Milestone 1 runs locally (electron .);
  packaging (electron-builder + notarization) is an explicit follow-up.
- Touching dash/, mac/, gnome/, or the existing Tauri popover.
- Auto-update, telemetry, cloud sync, multi-window.

## 3. Architecture

New top-level directory app/ in the monorepo:

```
app/
├── package.json              # own package: electron, vite, react 19, typescript
├── electron/
│   ├── main.ts               # BrowserWindow lifecycle, 30s poll timer, IPC handlers
│   ├── cli.ts                # resolve codeburn binary path + spawn `codeburn … --json` (argv, no shell)
│   └── preload.ts            # contextBridge → window.codeburn.{getOverview,getModels,getPlans,getDevices,…}
├── renderer/
│   ├── index.html
│   ├── main.tsx
│   ├── App.tsx               # sidebar nav + window chrome (period/provider), section router (local state)
│   ├── styles/
│   │   └── indigo.css        # wireframe CSS ported verbatim (tokens + component classes)
│   ├── sections/
│   │   ├── Overview.tsx  Spend.tsx  Optimize.tsx  Models.tsx  Plans.tsx  Settings.tsx
│   ├── components/           # shared: Window chrome, Panel, StatCard, CapsuleChart, StackedBars,
│   │                         #         Sankey, ListRow, Track, SegTabs, etc. (extracted from wireframe)
│   ├── lib/
│   │   ├── ipc.ts            # typed wrappers over window.codeburn.*
│   │   └── types.ts          # TS types mirroring each CLI JSON payload
│   └── hooks/                # useOverview(period), useModels(), … (poll + cache)
└── vite.config.ts
```

## 3. Architecture (cont. 1)

Process model
- Main process is the only place that touches the CLI or the filesystem. It:
  - resolves the codeburn binary path (persisted-path file → PATH fallback across brew/nvm/volta/asdf,
    mirroring mac/Sources/CodeBurnMenubar/Security/CodeburnCLI.swift);
  - spawns codeburn <subcommand> --json … as plain argv (no shell), with a hard timeout (~45s) and a
    cap on concurrent spawns;
  - exposes IPC handlers per data need; re-polls every 30s and on user action (period/provider change,
    manual refresh);
  - handles the "CLI not found / non-zero exit / bad JSON" states → surfaces the wireframe's empty /
    permission-denied states (§7 "States & trust").
- Renderer runs with contextIsolation: true, nodeIntegration: false. It receives typed data over
  IPC and renders. No Node, no direct spawn.
- preload exposes a minimal, typed window.codeburn surface via contextBridge.

Binary resolution reuses the menubar approach; if codeburn cannot be found, the app shows a
first-run "point me at your codeburn CLI" state rather than crashing.
