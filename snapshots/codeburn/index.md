# Overview

CodeBurn tracks token usage, cost, and performance across **42 AI coding tools**. See exactly where your budget goes.

Everything runs locally. No wrapper, no proxy, no API keys. CodeBurn reads session data directly from disk and prices every call using [LiteLLM](https://github.com/BerriAI/litellm).

## Key Features

- **Cost tracking** \- prices every API call using input, output, cache read, cache write, and web search token counts
- **13 task categories** \- classified from tool usage patterns, fully deterministic (no LLM calls)
- **Daily breakdowns** \- per-project, per-model, per-activity with one-shot rate
- **[Sessions and pull requests](https://codeburn.app/docs/sessions)** \- every session with its cost, why a Claude Code session cost what it did, and spend per pull request
- **[Projects](https://codeburn.app/docs/projects)** \- one project per git repository, with a project picker and spend by branch
- **[Models](https://codeburn.app/docs/models)** \- per-model token and cost table with filtering and grouping
- **[Optimize](https://codeburn.app/docs/optimize)** \- scans for waste patterns and gives copy-paste fixes
- **[Compare](https://codeburn.app/docs/compare)** \- side-by-side model performance and efficiency metrics
- **[Yield](https://codeburn.app/docs/yield)** \- correlates AI sessions with git commits to track productive spend
- **[Menu bar](https://codeburn.app/docs/menubar)** \- native macOS app showing today's spend at a glance
- **[GNOME extension](https://codeburn.app/docs/gnome)** \- same functionality on Linux
- **[VS Code extension](https://codeburn.app/docs/vscode)** \- status bar spend, a summary and the dashboard in VS Code, Cursor, Windsurf, Antigravity and VSCodium
- **[Plans & Currency](https://codeburn.app/docs/plans)** \- subscription tracking in 162 currencies
- **[Quotas](https://codeburn.app/docs/quotas)** \- 5-hour, weekly and monthly limits for each coding plan, read with the logins already on your machine
- **[Updates](https://codeburn.app/docs/updates)** \- `codeburn update` updates the CLI, the menu bar app and the desktop app

## How It Works

AI coding tools store session transcripts on disk as JSONL files, SQLite databases, or JSON. CodeBurn discovers these files, parses token usage from each turn, and prices them using the LiteLLM model pricing database.

The result is a full breakdown: which model, which project, which task type, and how much each cost. The interactive [dashboard](https://codeburn.app/docs/dashboard) lets you switch between time periods, toggle providers, and drill into individual sessions.

## Quick Start

```
npm install -g codeburn
codeburn
```

That's it. CodeBurn auto-detects which AI tools you use and shows the dashboard. See [Installation](https://codeburn.app/docs/installation) for more options.
