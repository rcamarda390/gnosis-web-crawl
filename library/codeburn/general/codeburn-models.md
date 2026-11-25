---
title: "Models"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/models
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Models."
relates_to:
---

# Models

> Source: https://codeburn.app/docs/models · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Models.

Per-model token and cost breakdown with filtering, grouping, and multiple output formats.

codeburn models output

## Usage

```
codeburn models                        # per-model table (last 30 days)
codeburn models --by-task              # explode each model into per-task-type rows
codeburn models --by-agent             # explode each model into per-agent rows (Claude subagents)
codeburn models --top 10               # only the top 10 by cost
codeburn models --min-cost 1.00        # hide rows below $1.00
codeburn models --no-totals            # suppress the footer totals row
codeburn models --format markdown      # paste-friendly markdown table
codeburn models --format csv           # CSV output
codeburn models --task feature         # filter to feature-development work
codeburn models --provider claude      # filter to one provider
```

## Breakdowns

The dashboard shows daily cost chart, per-project, per-model (Opus, Sonnet, Haiku, GPT-5, GPT-4o, Gemini, Kiro, and more), per-activity with one-shot rate, core tools, shell commands, and MCP servers.

The models command gives you a dedicated table view with full token counts and cost per model, plus the ability to filter by task type or provider and group by task.

## Model Grouping

Rows merge by normalized display name, so minimax/MiniMax-M3 andMiniMaxAI/MiniMax-M3 land in one MiniMax M3 row instead of two. --format json carries the underlying ids in a rawModelsfield, so a cached and an uncached route stay visible. The desktop Trend and Spend charts group the same way, and their tooltips list the routes when more than one fed a segment.

## One-Shot Rate

For categories that involve code edits, CodeBurn detects edit/test/fix retry cycles (Edit, Bash, Edit patterns). The one-shot column shows the percentage of edit turns that succeeded without retries.

Coding at 90% means the AI got it right first try 9 out of 10 times. A low one-shot rate indicates the model is struggling with edits and burning tokens on retry loops.

## Cost Tracking

Prices every API call using input, output, cache read, cache write, and web search token counts. Fast mode multiplier for Claude. Pricing fetched from [LiteLLM](https://github.com/BerriAI/litellm) and cached locally for 24 hours. Hardcoded fallbacks for all Claude and GPT models to prevent mispricing.

## Pricing Details

Prices are fetched from the [LiteLLM model pricing database](https://github.com/BerriAI/litellm/blob/main/model_prices_and_context_window.json) and auto-cached for 24 hours at ~/.cache/codeburn/. The pricing engine handles:

- Input tokens
- Output tokens
- Cache write tokens
- Cache read tokens
- Web search costs
- Fast mode multiplier (Claude)

Hardcoded fallbacks ship for all Claude and GPT-5 models to prevent fuzzy matching mispricing. If you see $0.00 for a model, use [model aliases](by-subject/codeburn/general/codeburn-model-aliases.md) to map it to a known name.

## Task Categories

13 categories classified from tool usage patterns and user message keywords. No LLM calls, fully deterministic.

| Category | Trigger |
| --- | --- |
| Coding | Edit, Write tools |
| Debugging | Error/fix keywords + tool usage |
| Feature Dev | "add", "create", "implement" keywords |
| Refactoring | "refactor", "rename", "simplify" |
| Testing | pytest, vitest, jest in Bash |
| Exploration | Read, Grep, WebSearch without edits |
| Planning | EnterPlanMode, TaskCreate tools |
| Delegation | Agent tool spawns |
| Git Ops | git push/commit/merge in Bash |
| Build/Deploy | npm build, docker, pm2 |
| Brainstorming | "brainstorm", "what if", "design" |
| Conversation | No tools, pure text exchange |
| General | Skill tool, uncategorized |
