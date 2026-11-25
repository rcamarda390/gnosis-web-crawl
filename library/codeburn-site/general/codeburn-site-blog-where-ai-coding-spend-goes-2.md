---
title: "Less Than Half My AI Coding Spend Is Actually Writing Code: Model Breakdown by Task"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/blog/where-ai-coding-spend-goes
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use Less Than Half My AI Coding Spend Is Actually Writing Code: Model Breakdown by Task."
relates_to:
  - by-subject/codeburn-site/general/codeburn-site-blog-where-ai-coding-spend-goes.md
  - by-subject/codeburn-site/general/codeburn-site-blog-where-ai-coding-spend-goes-3.md
---

# Less Than Half My AI Coding Spend Is Actually Writing Code

> Source: https://codeburn.app/blog/where-ai-coding-spend-goes · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Less Than Half My AI Coding Spend Is Actually Writing Code: Model Breakdown by Task.

## Model Breakdown by Task

The models command gives you a per-model cost table. Add --by-task and it explodes each model into rows for every task type it was used for.

```
codeburn models --by-task
```

Per-model, per-task token and cost breakdown across Claude Opus 4.6, GPT-5.5, Sonnet 4.6, Haiku 4.5, and CursorPer-model, per-task token and cost breakdown across Claude Opus 4.6, GPT-5.5, Sonnet 4.6, Haiku 4.5, and Cursor

This is real data from a 30-day window. Opus 4.6 spent $119.68 on Coding alone, with 604.4K output tokens and 155.1M cache reads. GPT-5.5 on Codex did $4.63 on Feature Dev and $2.59 on Coding. Sonnet 4.6 handled Exploration for $2.04 with 1.1M cache reads. Haiku 4.5 did lightweight Exploration at $0.297.

The table shows Input, Output, Cache Write, Cache Read, Total tokens, and Cost for every combination. You can see exactly where each model earns its keep and where it might be overkill.

```
codeburn models --task debugging --provider claude
codeburn models --top 5
codeburn models --format markdown
```

Filter by task, provider, or limit to top N. The markdown format is useful for pasting into PRs or team docs.

## Waste Detection

The optimize command scans your session history and your local config for specific, fixable waste patterns. Every finding includes the estimated token and dollar savings, and a ready-to-paste fix.

```
codeburn optimize
```

CodeBurn optimize output showing Health: F (20/100), 6 issues found, with potential savings of ~25.4M tokens (~$17.18)CodeBurn optimize output showing Health: F (20/100), 6 issues found, with potential savings of ~25.4M tokens (~$17.18)

This scan found 6 issues across 54 sessions and $216.35 of spend. Total potential savings: ~25.4M tokens, roughly $17.18 or 8% of the total. The setup health grade is F (20/100).

The first finding flags 2 expensive sessions with weak delivery signals. One session cost $116.17 with 28 retries. Another cost $4.20 with no edit turns at all. These are review candidates, not proof of waste. CodeBurn flags them so you can decide whether the work was worth its cost before it becomes a habit.

The second finding identifies 9 context-heavy sessions where input/cache tokens swamp output. One session had 4.0M effective input vs 40.1K output (98.6:1 ratio). That usually means stale context carryover or abandoned runs that loaded too much.

Things optimize catches:

- Duplicate file reads across sessions. Fix: add to CLAUDE.md context.
- Uncapped bash output. Fix: export BASH_MAX_OUTPUT_LENGTH=4096
- Unused MCP servers. Each adds tool-schema overhead to every message.
- Ghost agents, skills, and slash commands. Defined but never invoked.
- Bloated CLAUDE.md files. Counted with @-import expansion.
- Low-worth expensive sessions. High cost, no edits, no delivery.
- Context-heavy sessions. Input:output ratio above 25:1.
- Session outliers. Sessions costing 2x+ the project average.

Run it again after making changes. It tracks state over a 48-hour window and classifies each finding as new, improving, or resolved.

## Model Comparison

The compare command puts two models side by side with performance and efficiency metrics drawn from your own usage data.

```
codeburn compare
```

CodeBurn compare: Opus 4.6 vs Opus 4.7 showing one-shot rates, cost per edit, cache hit rates, and category head-to-head barsCodeBurn compare: Opus 4.6 vs Opus 4.7 showing one-shot rates, cost per edit, cache hit rates, and category head-to-head bars

This comparison shows Opus 4.6 vs Opus 4.7 from real sessions. Opus 4.6 has an 88.2% one-shot rate across 8,371 calls and $662.73 total cost. Opus 4.7 has 89.9% across 1,266 calls and $279.10.

The Category Head-to-Head breaks it down further. On coding tasks, Opus 4.6 gets 90.8% one-shot (455 turns) while Opus 4.7 gets 70.4% (27 turns). On debugging, Opus 4.7 hits 100% across 12 turns. The numbers tell a nuanced story: one model is not universally better. It depends on the task.

Working Style panel shows delegation rate, planning rate, average tools per turn, and fast mode usage. Context panel shows total calls, cost, input/output tokens, edit turns, and self-corrections.
