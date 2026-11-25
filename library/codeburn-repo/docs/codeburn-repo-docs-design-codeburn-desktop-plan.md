---
title: "CodeBurn Desktop Implementation Plan"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Desktop Implementation Plan."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-codeburn-desktop-plan-2.md
---

# CodeBurn Desktop Implementation Plan

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/codeburn-desktop-plan.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Desktop Implementation Plan.

> For agentic workers: REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (- [ ]) syntax for tracking. Each task runs its own TDD cycle (write failing test → confirm red → implement → confirm green → commit).

Goal: A standalone Electron desktop app that renders the approved v6 "indigo instrument" wireframes, fed entirely by spawning the codeburn CLI for JSON.

Architecture: New app/ workspace. Electron main process resolves + spawns codeburn <sub> --format json|menubar-json (plain argv, no shell), decodes typed payloads, pushes to the renderer (React 19 + Vite) over a typed contextBridge IPC surface, and re-polls on a 30s timer + on demand. All aggregation stays CLI-side; the renderer is a pure view and never fabricates data. Wireframe CSS is ported verbatim as the design system.

Tech Stack: Electron, TypeScript, React 19, Vite 6, Vitest + React Testing Library. Data via codeburn CLI subprocess. No new runtime deps in the CLI beyond the two small JSON emitters (T1).

Design source of truth: codeburn-desktop-wireframes.html (repo root). Each renderer section is a near-verbatim port of the matching <section> block; do not redesign.

Spec: docs/design/codeburn-desktop.md.

## Global Constraints

- Do not modify dash/, mac/, gnome/, appstore/, or the gitignored desktop/ Tauri experiment. New code lives in app/ (renderer/main) and src/ (only the two T1 emitters + their tests).
- Electron security: contextIsolation: true, nodeIntegration: false, sandbox: true where feasible; renderer gets Node access ONLY through the typed preload bridge. No remote content loaded — renderer is local files only.
- Data contract = spawn CLI, decode JSON, poll. No HTTP server, no daemon, no importing src/ into the app. Never render fabricated numbers; missing/failed data → the wireframe's honest loading/empty/permission states.
- Binary resolution mirrors the mac app: resolve codeburn via a persisted path file, then PATH search (brew/nvm/volta/asdf), then a first-run "locate CLI" state. Reference: mac/Sources/CodeBurnMenubar/Security/CodeburnCLI.swift.
- Poll cadence: 30s timer + immediate refresh on period/provider change and manual refresh; hard per-spawn timeout ~45s; cap concurrent spawns.
- Theme: dark only this milestone (light is M2).
- Packaging: none this milestone — app runs via npm --prefix app run dev (Vite + Electron). Signing/notarization/codeburn app launcher are M2.
- Repo pattern: app/ is a standalone package (own package.json), like dash/. No npm workspaces exist. Hook into root build via a build:app script only in M2; M1 stays self-contained.
- CLI subcommand flags are --format json, not --json. Exact commands are in the Data Contract table below.

## Shared Interface Contracts

These are defined once and referenced by every task. Implementers must use these exact names/types.
