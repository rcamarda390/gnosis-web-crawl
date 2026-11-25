---
title: "3commas-api mcp--tools--get_signal_bot_stats"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_signal_bot_stats
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_signal_bot_stats."
relates_to:
---

# 3commas-api mcp--tools--get_signal_bot_stats

> Source: https://trade.3commas.io/docs/mcp/tools/get_signal_bot_stats · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_signal_bot_stats.

### Description

Get daily performance chart data for a Signal Bot. Set period to week, month or all time; the default is all time. Each array item has date (YYYY-MM-DD), maxOpenedPositions (peak simultaneous positions), lastOpenedPositions (end-of-day positions), and cumulativeProfitLossPercents (sum of completed trade PnL percentages up to that day, in percentage points).

Required permission: signal_bot:read.

Prompt example

Show this month’s daily stats for Signal Bot bot-code.

### Input Schema

```
{
  "type": "object",
  "properties": {
    "code": {
      "type": "string",
      "minLength": 1,
      "description": "Code that identifies the bot, available in bot list results."
    },
    "period": {
      "type": "string",
      "enum": [
        "week",
        "month",
        "all time"
      ],
      "description": "Chart period; defaults to all time."
    }
  },
  "required": [
    "code"
  ],
  "additionalProperties": false
}
```

* Description
* Input Schema
