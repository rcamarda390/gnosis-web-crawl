---
title: "Overview"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Overview."
relates_to:
---

# Overview

> Source: https://codeburn.app/docs · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Overview.

CodeBurn tracks token usage, cost, and performance across 42 AI coding tools. See exactly where your budget goes.

Everything runs locally. No wrapper, no proxy, no API keys. CodeBurn reads session data directly from disk and prices every call using [LiteLLM](https://github.com/BerriAI/litellm).

## Key Features

- Cost tracking \- prices every API call using input, output, cache read, cache write, and web search token counts
- 13 task categories \- classified from tool usage patterns, fully deterministic (no LLM calls)
- Daily breakdowns \- per-project, per-model, per-activity with one-shot rate
- [Sessions and pull requests](by-subject/codeburn/general/codeburn-sessions.md) \- every session with its cost, why a Claude Code session cost what it did, and spend per pull request
- [Projects](by-subject/codeburn/general/codeburn-projects.md) \- one project per git repository, with a project picker and spend by branch
- [Models](by-subject/codeburn/general/codeburn-models.md) \- per-model token and cost table with filtering and grouping
- [Optimize](by-subject/codeburn/general/codeburn-optimize.md) \- scans for waste patterns and gives copy-paste fixes
- [Compare](by-subject/codeburn/general/codeburn-compare.md) \- side-by-side model performance and efficiency metrics
- [Yield](by-subject/codeburn/general/codeburn-yield.md) \- correlates AI sessions with git commits to track productive spend
- [Menu bar](by-subject/codeburn/general/codeburn-menubar.md) \- native macOS app showing today's spend at a glance
- [GNOME extension](by-subject/codeburn/general/codeburn-gnome.md) \- same functionality on Linux
- [VS Code extension](by-subject/codeburn/general/codeburn-vscode.md) \- status bar spend, a summary and the dashboard in VS Code, Cursor, Windsurf, Antigravity and VSCodium
- [Plans & Currency](by-subject/codeburn/general/codeburn-plans.md) \- subscription tracking in 162 currencies
- [Quotas](by-subject/codeburn/general/codeburn-quotas.md) \- 5-hour, weekly and monthly limits for each coding plan, read with the logins already on your machine
- [Updates](by-subject/codeburn/general/codeburn-updates.md) \- codeburn update updates the CLI, the menu bar app and the desktop app

## How It Works

AI coding tools store session transcripts on disk as JSONL files, SQLite databases, or JSON. CodeBurn discovers these files, parses token usage from each turn, and prices them using the LiteLLM model pricing database.

The result is a full breakdown: which model, which project, which task type, and how much each cost. The interactive [dashboard](by-subject/codeburn/general/codeburn-dashboard.md) lets you switch between time periods, toggle providers, and drill into individual sessions.

## Quick Start

```
npm install -g codeburn
codeburn
```

That's it. CodeBurn auto-detects which AI tools you use and shows the dashboard. See [Installation](by-subject/codeburn/general/codeburn-installation.md) for more options.
