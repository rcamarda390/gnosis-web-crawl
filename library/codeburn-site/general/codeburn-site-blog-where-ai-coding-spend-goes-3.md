---
title: "Less Than Half My AI Coding Spend Is Actually Writing Code: Yield Tracking"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/blog/where-ai-coding-spend-goes
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use Less Than Half My AI Coding Spend Is Actually Writing Code: Yield Tracking."
relates_to:
  - by-subject/codeburn-site/general/codeburn-site-blog-where-ai-coding-spend-goes.md
  - by-subject/codeburn-site/general/codeburn-site-blog-where-ai-coding-spend-goes-2.md
---

# Less Than Half My AI Coding Spend Is Actually Writing Code

> Source: https://codeburn.app/blog/where-ai-coding-spend-goes · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Less Than Half My AI Coding Spend Is Actually Writing Code: Yield Tracking.

## Yield Tracking

The yield command answers the question most cost trackers ignore: did any of this code actually ship?

```
codeburn yield
```

CodeBurn yield output: $0.00 Productive (0 sessions shipped to main), $143.95 Abandoned (12 sessions never committed)CodeBurn yield output: $0.00 Productive (0 sessions shipped to main), $143.95 Abandoned (12 sessions never committed)

It cross-references AI session timestamps with git commit history. Each session gets classified:

- Productive: commits from this session landed in main.
- Reverted: commits were later reverted.
- Abandoned: no commits near the session, or commits never merged.

In this example, $143.95 across 12 sessions was classified as Abandoned. That does not mean the work was wasted. Research, prototyping, and exploration often do not produce commits. But if you see this pattern consistently, it is worth asking whether those sessions produced value or just burned tokens.

## Subscription Plans

Track whether your subscription is worth the price.

```
codeburn plan set claude-max     # $200/month
codeburn plan set cursor-pro     # $20/month
codeburn plan set custom --monthly-usd 200 --provider codex
```

The dashboard shows overage tracking per provider. If you are on Claude Max at $200/month but only using $80 of API-equivalent value, you might be better off on Pro. If you are consistently hitting $300+, the subscription is saving you money.

## 31 Providers, Zero Config

CodeBurn auto-detects which AI coding tools you use by reading session data from their default locations on disk. No setup required.

Supported tools: Claude Code, Claude Desktop, Codex, Cursor, Gemini CLI, GitHub Copilot, Goose, Windsurf (Antigravity), Cline, Roo Code, KiloCode, OpenCode, Kiro, Kimi Code CLI, Mistral Vibe, IBM Bob, Droid, OpenClaw, Pi, OMP, Qwen, and Crush.

If you use multiple tools, press p in the dashboard to toggle between them, or use the --provider flag on any command:

```
codeburn today --provider claude
codeburn models --provider codex
codeburn optimize --provider cursor
```

## Menu Bar and GNOME Extension

On macOS, codeburn menubarinstalls a native Swift app that sits in your menu bar. It shows today's spend at a glance. Click to open a popover with agent tabs, period switcher, trend and forecast data, activity breakdown, and export options. Auto-refreshes every 30 seconds.

On Linux, a GNOME Shell extension provides the same functionality in the top panel.

## Export and Automation

Every view has a machine-readable output format.

```
codeburn report --format json          # full dashboard as JSON
codeburn status --format json          # compact today + month
codeburn export                        # CSV
codeburn export -f json                # JSON export
codeburn report --format json | jq '.projects'
```

The JSON output includes every panel from the dashboard: overview, daily breakdown, projects, models with token counts, activities with one-shot rates, core tools, MCP servers, and shell commands. Pipe to jq, feed into a dashboard, or build automations on top of it.
