---
title: "Command reference"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Command reference."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-cli-2.md
---

# Command reference

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/cli.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Command reference.

Every CodeBurn command and keyboard shortcut, plus the report-focused flags for filtering, JSON output, and diagnosing detection.

Run codeburn for the dashboard, or use a subcommand below. Most commands also accept --provider, --project / --exclude, and a period flag (-p today|week|30days|month|all|lifetime).

Dashboard & reports

| Command | What it does |
|---------|--------------|
| codeburn | Interactive dashboard, today (falls back to the last 7 days when today is empty) |
| codeburn today | Today's usage |
| codeburn month | This calendar month's usage |
| codeburn overview | Plain-text monthly summary, copy-pasteable (--no-color, --from/--to) |
| codeburn report -p 30days | Rolling 30-day window |
| codeburn report -p all | Every recorded session |
| codeburn report --from 2026-04-01 --to 2026-04-10 | An exact date range |
| codeburn report --format json | Full dashboard data as JSON, printed to stdout |
| codeburn report --refresh 60 | Auto-refresh every 60s (the minimum and default; --refresh 0 disables) |

Status & export

| Command | What it does |
|---------|--------------|
| codeburn status | Compact one-liner: today + month totals |
| codeburn status --format json | The same totals as JSON |
| codeburn export | CSV covering today, 7 days, and 30 days |
| codeburn export -f json | Export as JSON instead of CSV |
| codeburn export -f json -o <dir>/ | Write the export inside a folder, as codeburn-export-YYYY-MM-DD.json |

Sync (team telemetry) _preview_

| Command | What it does |
|---------|--------------|
| codeburn sync setup <url> | One-time setup: OIDC login via browser, stores token securely |
| codeburn sync push | Push unsent usage to remote endpoint (default: last 7 days) |
| codeburn sync push --since 30d | Push a larger window |
| codeburn sync status | Show endpoint, auth state, last sync time |
| codeburn sync logout | Revoke token and remove credentials |
| codeburn sync reset --confirm | Clear sent-ledger (re-send all data on next push) |

## Command reference (continued 1)

Sync sends token counts, costs, models, and projects, never prompts or code. This feature is in preview; the protocol may change between releases. See [sync/](https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/) for details.

Web & devices

| Command | What it does |
|---------|--------------|
| codeburn web | Local browser dashboard with charts (http://localhost:4747) |
| codeburn share --pair | Share this device's usage to your other devices (PIN pairing) |
| codeburn devices add | Find and pair a nearby device |
| codeburn devices | Combined usage totals across your paired devices |

Analysis

| Command | What it does |
|---------|--------------|
| codeburn quota | Live provider capacity: quota windows for each signed-in coding tool |
| codeburn quota --format json | The same capacity readings as JSON |
| codeburn gateway-totals | Show whether Vercel AI Gateway spend counts toward totals (include, exclude) |
| codeburn doctor | Per-provider detection status: paths probed, sessions found, parse health (--json, --provider) |
| codeburn audit | Per provider-model token source table: where every number comes from |
| codeburn context | What fills a session's context window: interactive browser (Claude Code and Codex) |
| codeburn context <id> --json | The same context tree, scriptable |
| codeburn optimize | Scan for waste and print copy-paste fixes (last 30 days) |
| codeburn optimize -p week | Scope the waste scan to the last 7 days |
| codeburn compare | Side-by-side model comparison |
| codeburn yield | Productive vs reverted/abandoned spend, correlated against git |
| codeburn yield -p 30days | Yield analysis for the last 30 days |

Fix & control
