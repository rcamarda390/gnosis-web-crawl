---
title: "JSON Output"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/json-output
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use JSON Output."
relates_to:
---

# JSON Output

> Source: https://codeburn.app/docs/json-output · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use JSON Output.

Structured JSON output for scripting, integrations, and data analysis.

## Full Dashboard JSON

```
codeburn report --format json             # 7-day report
codeburn today --format json              # today's data
codeburn month --format json              # this month
codeburn report -p 30days --format json   # 30-day window
```

## What It Includes

Top-level keys in the full report JSON:

- generated, currency, period, periodKey \- report metadata
- overview \- cost, proxiedCost, netCost, savings, estimatedCost, calls, sessions, cacheHitPercent, tokens
- daily \- per-day breakdown
- projects \- per-project with avgCostPerSession
- models \- per-model token counts
- unpricedModels \- models with usage but no pricing data
- activities \- per-task with one-shot rates
- tools \- tool usage frequency
- mcpServers \- MCP server usage
- shellCommands \- shell command frequency
- skills \- per-skill usage and cost
- subagents, claudeAgentTypes \- subagent and Claude Code agent-type usage
- topSessions \- top 5 sessions by cost + savings
- plan, plans \- subscription plan usage summary (when configured)

## Using with jq

```
codeburn report --format json | jq '.projects'
codeburn today --format json | jq '.overview.cost'
codeburn month --format json | jq '.models[] | {name, cost}'
```

## Lighter Alternatives

- codeburn status --format json \- today and month totals only
- codeburn export -f json \- file export
- codeburn status --format menubar-json \- format used by menu bar and GNOME extension
