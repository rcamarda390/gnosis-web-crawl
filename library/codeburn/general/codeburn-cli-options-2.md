---
title: "Command-Line Options: Sharing & devices"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/cli-options
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Command-Line Options: Sharing & devices."
relates_to:
  - by-subject/codeburn/general/codeburn-cli-options.md
---

# Command-Line Options

> Source: https://codeburn.app/docs/cli-options · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Command-Line Options: Sharing & devices.

## Sharing & devices

| Command | Description | Key flags |
| --- | --- | --- |
| codeburn share [status] | Securely share this device's usage with your other devices | --port, --pair, --always, --format |
| codeburn devices [scan|add|rm] | Combined usage across your paired devices | --pin, -p/--period, --port, --format |
| codeburn identity | Show this device's identity for sharing | --format |

## Integrations & maintenance

| Command | Description | Key flags |
| --- | --- | --- |
| codeburn menubar | Install and launch the macOS menu bar app | --force |
| codeburn mcp | Run a Model Context Protocol server (stdio) exposing usage + savings to AI agents | — |
| codeburn antigravity-hook <install|uninstall> | Install or remove exact Antigravity CLI usage capture | --force |
| codeburn sync <setup|push|auto|status|logout|reset> | Sync AI usage telemetry to a remote OTLP endpoint | setup <url>; push --since, --dry-run, --attribution; auto <enable|run|status|disable>; reset --confirm |
| codeburn guard <install|uninstall|status|refresh|allow> | Opt-in, removable session-time hooks for Claude Code (budget caps, openers, yield checkpoint) | install --global, --project, --statusline; allow [sessionId] |
| codeburn act <list|undo|apply-model|report> | Review and undo changes CodeBurn has applied | list --json; undo [id] --last, --force; apply-model <project>; report --json |

## Global Flags

--verbose and --timezone are program-level: pass them before the subcommand, e.g. codeburn --timezone Asia/Tokyo report. The rest are per-command flags supported by most reporting commands.

| Flag | Description |
| --- | --- |
| --verbose | Print warnings to stderr on read failures and skipped files |
| --timezone <zone> | IANA timezone for date grouping (e.g. Asia/Tokyo, America/New\_York) |
| --provider <name> | Filter to a single provider |
| --project <name> | Filter to matching projects (repeatable) |
| --exclude <name> | Exclude matching projects (repeatable) |
| --from <date> | Start date (YYYY-MM-DD) |
| --to <date> | End date (YYYY-MM-DD) |
| -p, --period <period> | Preset period (today, week, 30days, month, all, lifetime) |
| --format <fmt> | Output format (varies by command: tui, json, csv, markdown, etc.) |
| --refresh <seconds> | Auto-refresh interval in seconds on dashboard commands (default 60, minimum 60; 0 disables) |

## Models Flags

Additional flags for codeburn models.

| Flag | Description |
| --- | --- |
| --by-task | One row per (provider, model, task) instead of one row per (provider, model) |
| --by-agent | One row per (provider, model, agent); Claude subagent transcripts only |
| --top <n> | Show only the top N rows by cost |
| --min-cost <usd> | Hide rows below this cost threshold |
| --task <type> | Filter to a specific task category (e.g. feature, debugging, refactoring) |
| --no-totals | Suppress the footer totals row |
| --format <fmt> | Output format: table, markdown, json, csv |
