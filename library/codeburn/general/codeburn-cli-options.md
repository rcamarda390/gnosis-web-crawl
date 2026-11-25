---
title: "Command-Line Options"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/cli-options
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Command-Line Options."
relates_to:
  - by-subject/codeburn/general/codeburn-cli-options-2.md
---

# Command-Line Options

> Source: https://codeburn.app/docs/cli-options · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Command-Line Options.

Complete reference for all CodeBurn CLI commands and flags.

## Reports & dashboards

| Command | Description | Key flags |
| --- | --- | --- |
| codeburn / codeburn report | Interactive usage dashboard (opens on Today, 7 days when today is empty) | -p/--period, --day, --from/--to, --provider, --format, --project, --exclude, --refresh |
| codeburn today | Today's usage dashboard | --provider, --format, --project, --exclude, --refresh |
| codeburn month | This month's usage dashboard | --provider, --format, --project, --exclude, --refresh |
| codeburn overview | Plain-text, copy-pasteable usage overview (default: this month) | -p/--period, --from/--to, --provider, --project, --exclude, --no-color |
| codeburn status | Compact status output (today + month) | --format, --scope, --provider, --project, --exclude, --period, --day, --from/--to, --days, --no-optimize, --no-timeline |
| codeburn export | Export usage data to CSV or JSON | -f/--format, -o/--output, --from/--to, --provider, --project, --exclude |
| codeburn web | Open the local web dashboard in your browser | -p/--period, --from/--to, --provider, --project, --exclude, --port, --no-open |

## Analysis

| Command | Description | Key flags |
| --- | --- | --- |
| codeburn models | Per-model token + cost table, optionally exploded by task or agent | -p/--period, --from/--to, --provider, --task, --by-task, --by-agent, --top, --min-cost, --no-totals, --format |
| codeburn sessions | Full per-session usage report | -p/--period, --from/--to, --provider, --format, --by-pr, --by-work-unit, --no-pager |
| codeburn optimize | Find token waste and get exact fixes, with optional interactive apply | -p/--period, --from/--to, --provider, --format, --json, --apply, --yes, --dry-run, --only |
| codeburn compare | Compare two AI models side-by-side | -p/--period, --provider, --format, --model-a, --model-b |
| codeburn audit | Token audit: raw provider token fields vs. CodeBurn's displayed totals | -p/--period, --from/--to, --provider, --format |
| codeburn yield | Track which AI spend shipped to main vs. reverted/abandoned _(experimental)_ | -p/--period, --provider, --format |
| codeburn spend | Emit model x project spend flow data | -p/--period, --from/--to, --provider, --format |
| codeburn context [session] | Context token breakdown per session: what fills the window, by role, block type, and tool _(experimental)_ | --list, --full, --json, --provider |
| codeburn codex-tps [session] | Retrospective Codex generated-tokens/sec estimate from rollout checkpoints _(experimental)_ | --json, --limit, --watch |
| codeburn doctor | Per-provider detection status: paths probed, sessions found, parse health | --provider, --json, --no-color |

## Pricing & plans

| Command | Description | Key flags |
| --- | --- | --- |
| codeburn budget | Set spend budgets and check current spend against them | --daily, --weekly, --monthly, --list, --remove, --check |
| codeburn plan [set|reset] [id] | Show or configure a subscription plan for overage tracking | --format, --monthly-usd, --provider, --reset-day |
| codeburn quota | Live provider capacity: the quota windows of every coding tool you are signed in to on this machine | --format, --no-color |
| codeburn currency [code] | Set display currency | --symbol, --reset |
| codeburn model-alias [from] [to] | Map an unknown provider model name to a canonical one for pricing | --remove, --list, --format |
| codeburn price-override [model] | Override or add local model pricing (USD per 1M tokens) | --input, --output, --cache-read, --cache-creation, --remove, --list, --format |
| codeburn model-savings [local] [baseline] | Track a local model as "savings" against a paid baseline instead of cost | --remove, --list |
| codeburn proxy-path [path] | Mark a project directory as routed through a subscription-backed LLM proxy | --remove, --list, --format |
