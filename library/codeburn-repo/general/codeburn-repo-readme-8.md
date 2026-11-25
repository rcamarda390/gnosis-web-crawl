---
title: "codeburn-repo README: Export"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use codeburn-repo README: Export."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-readme.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-7.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-9.md
---

# codeburn-repo README

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/README.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use codeburn-repo README: Export.

## Export

codeburn export writes your usage to a CSV folder or one JSON file, for a spreadsheet or your own scripts.

```bash
codeburn export                                  # CSV folder: today, 7 days and 30 days
codeburn export -f json                          # one JSON file
codeburn export -f json --from 2026-04-01 --to 2026-04-30 -o april.json
```

| Section | What it holds |
|---|---|
| summary, daily, activity, models | Cost, calls and tokens per period, day, kind of work and model |
| projects, sessions | Cost per project and per session, last 30 days |
| records | One row per API call, last 30 days |
| tools, mcp, shellCommands | Call counts per tool, MCP server and shell command, last 30 days |

The export contains counts, costs, timestamps, model names, project names, session ids, and tool, MCP server and shell command names. It never contains prompts, replies, code or file contents.

Every JSON file starts with a schema field (codeburn.export.v3). Read the [export reference](by-subject/codeburn-repo/docs/codeburn-repo-docs-export.md) for every field, the CSV files and the format versions.

## The manual

| Page | What is in it |
|---|---|
| [Commands](by-subject/codeburn-repo/docs/codeburn-repo-docs-cli.md) | Every command, every flag, every keyboard shortcut |
| [How it works](by-subject/codeburn-repo/docs/codeburn-repo-docs-how-it-works.md) | Pricing, task categories, and where each tool keeps its data |
| [Optimize](by-subject/codeburn-repo/docs/codeburn-repo-docs-optimize.md) | What is scanned, what --apply writes, how to read the grade |
| [Menu bar and tray](by-subject/codeburn-repo/docs/codeburn-repo-docs-menubar.md) | macOS, Windows (including WSL), and the Linux GNOME extension |
| [VS Code extension](by-subject/codeburn-repo/docs/codeburn-repo-docs-vscode.md) | Status bar, summary and dashboard in VS Code, Cursor, Windsurf, Antigravity and VSCodium |
| [Plans and quota](by-subject/codeburn-repo/docs/codeburn-repo-docs-plans-and-quota.md) | Subscription tracking and live provider limits |
| [Guard](by-subject/codeburn-repo/docs/codeburn-repo-docs-guard.md) | Budget caps for Claude Code |
| [Web dashboard](by-subject/codeburn-repo/docs/codeburn-repo-docs-web.md) | The browser view, and combining usage across your devices |
| [Yield](by-subject/codeburn-repo/docs/codeburn-repo-docs-yield.md) | Which spend actually shipped, correlated against git |
| [MCP](by-subject/codeburn-repo/docs/codeburn-repo-docs-mcp.md) | The local MCP server and its two tools |
| [Export](by-subject/codeburn-repo/docs/codeburn-repo-docs-export.md) | The CSV and JSON export: every field, period and file |
| [Configuration](by-subject/codeburn-repo/docs/codeburn-repo-docs-configuration.md) | Currency, model aliases, price overrides, environment variables |
| [Tools](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-readme.md) | One page per tool: data location, format, known quirks |
| [All docs](by-subject/codeburn-repo/docs/codeburn-repo-docs-readme.md) | The full index |

## Questions

My spend

<details>
<summary><strong>I know what the month cost. How much of it was wasted, and how would I know?</strong></summary>

Run codeburn optimize. It reads the last 30 days of sessions and your ~/.claude/ config, lists what cost tokens without earning them, and prints a Potential savings line in tokens and dollars for the period it scanned. Findings come in three groups: Fix now, which CodeBurn can apply for you, Habits, which is how you drive the next session, and FYI, which may well be money well spent. Each finding says whether its number is measured from your own token counts or modelled from an average. The setup gets a grade from A to F, and that grade rates the config, not the spending, so an expensive month with a clean setup still scores an A. See [Optimize](by-subject/codeburn-repo/docs/codeburn-repo-docs-optimize.md).

</details>

<details>
<summary><strong>Which sessions burn the most, and why?</strong></summary>

The desktop Overview and the terminal dashboard both list the five most expensive sessions. Click one in the app and you land on Sessions with the drawer open on it: project, models, tokens, and the per-model, per-category, per-branch and per-day split of that one session. codeburn sessions is the same list in the terminal. codeburn optimize flags sessions that cost more than twice their own project's average. The drawer usually shows the cause, such as one model doing most of the work or one category taking most of the turns. See [Drill-through](by-subject/codeburn-repo/docs/codeburn-repo-docs-drill-through.md).

</details>

<details>
<summary><strong>My agent spent an hour on a five-minute task. Where did the money go?</strong></summary>
