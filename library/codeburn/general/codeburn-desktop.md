---
title: "Desktop App"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/desktop
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Desktop App."
relates_to:
  - by-subject/codeburn/general/codeburn-desktop-2.md
---

# Desktop App

> Source: https://codeburn.app/docs/desktop · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Desktop App.

Everything CodeBurn knows about your AI spend, in a native window. No terminal, no Node install.

CodeBurn Desktop Overview: spend hero, per-provider chart, workflow card, and model efficiency for the selected period

## Installation

The app ships its own copy of the CodeBurn engine, so nothing else needs to be installed: no Node, no CLI. It reads the same session files and shares the same local cache as the CLI and menu bar, so all three always agree.

- macOS: [Apple Silicon .dmg](https://codeburn.app/download/mac-arm64) or [Intel .dmg](https://codeburn.app/download/mac-x64). Both builds are signed and notarized by Apple (Developer ID), so they open with no security warning.
- Windows: install from the [Microsoft Store](https://apps.microsoft.com/detail/9P0R4ZL5XMB8). Store installs are signed by Microsoft and update automatically. Prefer no Store? Download the [installer (.exe)](https://codeburn.app/download/windows-exe) directly. It is not signed, so SmartScreen asks once, and it does not update itself. The package carries the tray app too, and the desktop app owns its Menu bar and Capacity Dock switches. The [Capacity Dock](by-subject/codeburn/general/codeburn-menubar.md) is the edge-docked quota rail the macOS menu bar has: turn it on from the tray menu, where it is off by default and needs CodeBurn 0.9.24 or newer. Plugins are listed as coming soon on Windows.
- Linux: [.deb](https://codeburn.app/download/linux-deb) (recommended: installs into the app menu), [.rpm](https://codeburn.app/download/linux-rpm), or [AppImage](https://codeburn.app/download/linux-appimage).

All artifacts for the current version are on the [GitHub release page](https://github.com/getagentseal/codeburn/releases).

## The Nine Sections

- Overview: the period's spend hero with per-provider and per-model breakdowns, cache hit rate, the workflow card (correction rate, time-to-first-edit, pricing coverage, most-reworked files), and model efficiency.
- Sessions: every session with its captured title, project, models, and cost, so you find work by what it was about rather than by an id. Subagent sessions fold into their parent's row, and a Claude Code session opens a [why it cost](by-subject/codeburn/general/codeburn-sessions.md) view.
- Pull requests: spend attributed per pull request at turn granularity: which PRs your AI budget actually went into, with per-category breakdowns and the models that did the work, plus how each PR went. See [below](by-subject/codeburn/general/codeburn-desktop.md).
- Spend: daily spend by model, a cost flow from models to projects, the hour-of-day × weekday _spend punchcard_, and per-project session detail.
- Optimize: token-waste findings with exact fixes, from cache bloat to low read-edit ratios, with realized-savings tracking for applied fixes.
- Models: per-model tokens and cost, optionally split by task type.
- Compare: two models side by side on cost per edit, one-shot rate, and retry behaviour over your own real usage.
- Plans: subscription budgets and overage tracking, including live quota for Claude, Codex, Gemini, Copilot, Antigravity, Kimi, ZCode and Grok Bot. Quota is read from credentials those tools already wrote on this machine: no logins, no cookies, nothing written back. Where a provider publishes no quota endpoint, the row is an API-equivalent budget rather than a live provider window, and says so. See [Quotas](by-subject/codeburn/general/codeburn-quotas.md).
- Settings: default period, display currency, refresh cadence, daily budget alerts, device sharing, privacy controls, and a per-provider toggle for live quota. A provider you switch off is never read and never contacted.

## The Nine Sections (cont. 1)

CodeBurn Desktop Spend section: daily spend by model, model-to-project cost flow, and the hour-of-day spend punchcard

## Pull Requests

Each pull request card says how the work went, from local session data only: status, one shot or follow-up rounds, review runs, cost by phase, a timeline and the runs behind it. CodeBurn never calls GitHub. See [Sessions & Pull Requests](by-subject/codeburn/general/codeburn-sessions.md) for every field and how pull requests are detected.
