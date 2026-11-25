---
title: "Command reference: Command reference (continued 2)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/cli.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Command reference: Command reference (continued 2)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-cli.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-cli-3.md
---

# Command reference

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/cli.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Command reference: Command reference (continued 2).

## Command reference (continued 2)

| Command | What it does |
|---------|--------------|
| codeburn optimize --apply | Interactively apply config-class fixes (--yes, --dry-run, --only <ids>) |
| codeburn act list | Every change CodeBurn has applied, newest first |
| codeburn act undo <id> | Roll a change back (--last for the most recent, --force if files drifted) |
| codeburn act report | Realized vs estimated savings for applied fixes |
| codeburn guard install | Budget-cap hooks for Claude Code (--global, --statusline) |
| codeburn guard status | Show caps, install locations, and flagged projects |
| codeburn guard allow | Lift the hard cap for the current session |
| codeburn mcp | MCP server (stdio) exposing usage and savings to AI agents |

Models

| Command | What it does |
|---------|--------------|
| codeburn models | Per-model token + cost table (last 30 days) |
| codeburn models --by-task | Break each model into per-task-type rows |
| codeburn models --by-agent | Break each model into per-agent rows: which agent drove which model's spend ((main) covers non-agent sessions; --min-cost 0 shows sub-cent agents) |
| codeburn models --top 10 | Only the 10 most expensive models |
| codeburn models --unpriced | Only models with usage that currently price at $0 — the copyable form of the unpriced-models warning. Shows raw model IDs (not friendly names). Per-token gaps go to model-alias; subscription / flat-rate SKUs go to model-flat-rate. JSON keeps IDs exact |
| codeburn models --format markdown | Emit a paste-friendly markdown table |
| codeburn models --task feature | Filter to feature-development work |
| codeburn models --provider claude | Filter to a single provider |

## Command reference (continued 3)

DeepSeek and GLM/Z.ai rows carry a Peak / Off-peak column when their calls have usable timestamps. The split is a consumption report, not a repricing: both amounts are shares of the stored list-rate cost, so they always add up to the Cost column. DeepSeek peak hours are Mon–Fri 01:00–04:00 and 06:00–10:00 UTC (excluding Chinese public holidays), and their bill discounts off-peak usage to 0.5x. GLM/Z.ai peak hours are Mon–Fri 14:00–18:00 Singapore time, and the 0.5x off-peak discount applies to plan credits. Only first-party routes are split (dsh for DeepSeek, zcode for Z.ai): the same model reached through a gateway does not carry the vendor discount, and provider-billed costs are left alone.

## Command reference (continued 4)

Left/right arrow keys switch between Today, 7 Days, 30 Days, Month, 6 Months, and Lifetime (use --from / --to for an exact historical window). Up/down scroll the full dashboard one line, Page Up/Page Down move one screen, and Home/End jump to either end. The main Daily Activity panel shows at least 10 dates from scrollable full history: use j/k to move one day, Shift+Space/Space to page, and g/G to jump to either end. Panels flow in the same order across three columns at maximum width, two at medium width, and one when narrow. In the three-column layout, all columns widen equally by one character for every three additional terminal columns until the dashboard reaches the lesser of 256 characters or the widest renderable source row. Press q to quit, 1 2 3 4 5 6 as period shortcuts, c to open model comparison, or o to open optimize. Mouse-wheel scrolling is off so that click and drag still selects text for copying; press m to turn the wheel on for the rest of the run. Today, 7 Days, and concrete-day views refresh in place at most once per minute by default (--refresh 0 to disable) without changing the active view or scroll position. The heavier aggregate views remain static between deliberate navigation changes. The dashboard also shows average cost per session and the five most expensive sessions across all projects.
