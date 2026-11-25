---
title: "CodeBurn Desktop Implementation Plan: Task 0 — Scaffold + shell (BLOCKS ALL) · Opus 4.8 (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop Implementation Plan: Task 0 — Scaffold + shell (BLOCKS ALL) · Opus 4.8 (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-3.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-5.md
---

# CodeBurn Desktop Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop Implementation Plan: Task 0 — Scaffold + shell (BLOCKS ALL) · Opus 4.8 (cont. 1).

## Task 0 — Scaffold + shell (BLOCKS ALL) · Opus 4.8 (cont. 1)

Steps:
- [ ] 1. Port CSS. Copy the <style> block from codeburn-desktop-wireframes.html into renderer/styles/indigo.css verbatim (tokens + all .win/.sb/.ni/.bar/.panel/.phead/.stat/.plot/.bars/.sbars/.li/.track/.seg/.pop/.btn/.rail/.mini/.hint/.footer rules). No edits beyond removing the page-level .page/header/.toks/.principles doc-chrome rules not used by the app window.
- [ ] 2. spawnCli failing test (app/electron/cli.test.ts): given a fake binary that prints {"ok":1}, spawnCli(['status']) resolves to {ok:1}; a nonzero-exit binary rejects with CliError{kind:'nonzero'}; non-JSON stdout rejects bad-json; a hanging binary rejects timeout. Run → red.
- [ ] 3. Implement cli.ts: resolveCodeburnPath() (persisted-path file → PATH/brew/nvm/volta/asdf → null) and spawnCli (child_process.spawn, argv, no shell, collect stdout, timeout kill, JSON.parse). Run → green. Commit.
- [ ] 4. Electron shell: main.ts creates a ~1200×820 BrowserWindow (contextIsolation:true, nodeIntegration:false, preload), loads Vite dev URL / built dist/renderer/index.html; registers ipcMain.handle for each CodeburnBridge channel delegating to spawnCli; starts a 30s interval that emits a refresh event. preload.ts exposes window.codeburn via contextBridge. ipc.ts wraps it with types.
- [ ] 5. Window chrome + nav: App.tsx renders <Window> = <Sidebar> (traffic lights, gradient CodeBurn mark, nav items Overview/Spend/Optimize/Models/Plans/Settings with ⌘1–⌘5/⌘, keycaps, active-rail gradient, status line) + content area with <TopBar> (title, scope caption, period SegTabs Today/7D/30D/Month/6M/Custom, provider ProviderPop) + a section outlet switched by local section state. Match wireframe markup/classes exactly.
- [ ] 6. Sidebar test (Sidebar.test.tsx): renders 6 nav items; clicking "Spend" calls the onNavigate('spend') prop; active item has class on. Red → implement → green.

## Task 0 — Scaffold + shell (BLOCKS ALL) · Opus 4.8 (cont. 2)

- [ ] 7. Smoke: npm --prefix app run dev opens the window showing the shell + an Overview placeholder that calls getOverview('30days','all') and renders the raw current.cost (proves the end-to-end spawn→IPC→render path). If codeburn isn't found, the first-run "locate CLI" state shows instead. Commit.

Acceptance (Fable review): window launches; sidebar nav switches sections; getOverview round-trips real CLI JSON to the renderer; CLI-missing shows first-run state, not a crash; contextIsolation on, no nodeIntegration. tsc --noEmit + vitest green.
