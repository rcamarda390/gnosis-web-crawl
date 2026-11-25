---
title: "Dashboard"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/dashboard
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Dashboard."
relates_to:
---

# Dashboard

> Source: https://codeburn.app/docs/dashboard · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Dashboard.

The interactive TUI dashboard is the default way to explore your AI spend.

codeburn dashboard

## Launch

```
codeburn                        # opens on Today, or 7 days when today is empty
codeburn today                  # today's usage
codeburn month                  # this month's usage
```

## Dashboard Panels

- Overview \- total cost, calls, sessions, cache hit %
- Daily chart \- cost per day over the selected period
- Projects \- per-project breakdown with average cost per session
- Models \- per-model token counts and cost
- Activities \- per-task-type breakdown with one-shot rate
- Core tools \- tool usage frequency
- Shell commands \- most-used bash commands
- MCP servers \- MCP tool usage
- Top sessions \- five most expensive sessions across all projects

## Keyboard Shortcuts

| Key | Action |
| --- | --- |
| 1-6 | Switch period (Today, 7d, 30d, Month, 6m, Lifetime) |
| p | Toggle provider |
| c | Open model comparison |
| o | Open optimize findings |
| b | Go back |
| m | Turn on mouse-wheel scrolling (off by default, so click and drag selects text) |
| q | Quit |
| Arrow keys | Switch time periods |

## Auto-Refresh

The dashboard auto-refreshes every 60 seconds by default. Customize or disable:

```
codeburn report --refresh 120   # refresh every 2 minutes
codeburn report --refresh 0     # disable auto-refresh
```

## Reading the Dashboard

| Signal | What it might mean |
| --- | --- |
| Cache hit < 80% | System prompt or context is not stable |
| Lots of Read calls | Agent re-reading same files |
| Low 1-shot rate (30%) | Agent struggling with edits, retry loops |
| Opus dominating cost | Overpowered model for simple tasks |
| No MCP usage shown | Not using MCP, or config is broken |
| git status heavy | Agent exploring instead of executing |
| Conversation dominant | Agent talking instead of doing |

These are starting points, not verdicts. A 60% cache hit on a single experimental session is fine. A persistent 60% across weeks is a config issue.
