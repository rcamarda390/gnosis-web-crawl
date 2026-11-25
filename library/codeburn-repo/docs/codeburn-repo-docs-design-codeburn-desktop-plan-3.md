---
title: "CodeBurn Desktop Implementation Plan: File Structure"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop Implementation Plan: File Structure."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-4.md
---

# CodeBurn Desktop Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop Implementation Plan: File Structure.

## File Structure

```
app/
├── package.json                 # electron, vite, @vitejs/plugin-react, react, react-dom, typescript, vitest, @testing-library/react, jsdom
├── tsconfig.json
├── vite.config.ts               # base './', react plugin, build → app/dist/renderer
├── electron/
│   ├── main.ts                  # BrowserWindow, 30s timer, ipcMain handlers → spawnCli
│   ├── cli.ts                   # resolveCodeburnPath() + spawnCli(args): argv, no shell, timeout
│   └── preload.ts               # contextBridge → window.codeburn (CodeburnBridge)
├── renderer/
│   ├── index.html
│   ├── main.tsx
│   ├── App.tsx                  # sidebar nav + window chrome + section switch (local state)
│   ├── styles/indigo.css        # ported wireframe CSS (tokens + classes)
│   ├── lib/{ipc.ts,types.ts}
│   ├── hooks/usePolled.ts       # generic 30s poll + loading/error state
│   ├── components/              # Window, Sidebar, TopBar, Panel, Stat, CapsuleChart,
│   │                           #   StackedBars, Sankey, ListRow, Track, SegTabs, ProviderPop, Hint
│   └── sections/               # Overview, Spend, Optimize, Models, Plans, Settings (+ tests co-located)
│   └── test/setup.ts            # RTL + jsdom
└── (no changes to root package.json this milestone)

src/                             # CLI — T1 only
├── spend-flow.ts                # T1a: computeSpendFlow() + SpendFlow type
├── main.ts                      # T1a: register `spend` command; T1b: add --format json to devices/share
└── sharing/…                    # T1b: json serializers (thin)
tests/
├── spend-flow.test.ts           # T1a
└── devices-json.test.ts         # T1b
```

## Task 0 — Scaffold + shell (BLOCKS ALL) · Opus 4.8

Files:
- Create: app/package.json, app/tsconfig.json, app/vite.config.ts, app/renderer/index.html, app/renderer/main.tsx, app/renderer/App.tsx, app/renderer/styles/indigo.css, app/electron/{main,cli,preload}.ts, app/renderer/lib/{ipc,types}.ts, app/renderer/hooks/usePolled.ts, app/renderer/test/setup.ts
- Create components: app/renderer/components/{Window,Sidebar,TopBar,Panel,Stat,SegTabs,ProviderPop,Hint}.tsx
- Test: app/electron/cli.test.ts, app/renderer/components/Sidebar.test.tsx

Interfaces:
- Produces: the full CodeburnBridge (stubbed handlers that actually spawn for getOverview/cliStatus; other methods wired but may throw not-found until their emitter lands), resolveCodeburnPath(), spawnCli(args, {timeoutMs}): Promise<unknown>, usePolled(fetcher, deps), and all shared components/ + styles/indigo.css. Every later task consumes these.
