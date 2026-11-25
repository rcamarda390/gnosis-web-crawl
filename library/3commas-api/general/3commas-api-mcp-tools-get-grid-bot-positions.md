---
title: "3commas-api mcp--tools--get_grid_bot_positions"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_grid_bot_positions
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_grid_bot_positions."
relates_to:
---

# 3commas-api mcp--tools--get_grid_bot_positions

> Source: https://trade.3commas.io/docs/mcp/tools/get_grid_bot_positions · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_grid_bot_positions.

### Description

Get live Grid Bot positions using the cabinet position view data. rows is an array of strategies with _id, status, type (false Long, true Short), pairCode, price, lastPrice, currentPosition, totalProfitLoss, and profileStrategies. currentTrader has code, timezone and locale; strategyGroupType is classic. actions maps cabinet action names to {link, isGranted}. These links may contain __id__; use dedicated API tools for trading actions. More strategy fields and nullable values may be present.

In each row, currentPosition is price PnL in percentage points (5 means +5%), not a position amount. price is the entry reference price in the pair quote currency; after fills it is the USD-entry-volume-weighted average of the profile entry prices, including DCA/scale-in fills. While open, lastPrice is the comparison price. The cabinet calculates displayed USD PnL as max(totalEntryVolume - totalExitVolume, 0) * currentPosition / 10000 + totalProfitLoss / 10000; volumes are USD cents and totalProfitLoss is in 1/10000 USD. This formula gives PnL, not the current market value or quantity. Contract and inverse markets need exchange-specific quantity conversion.

Required permission: grid_bot:read.

Prompt example

Show live positions of Grid Bot bot-code.

### Input Schema

```
{
  "type": "object",
  "properties": {
    "code": {
      "type": "string",
      "minLength": 1,
      "description": "Code that identifies the bot, available in bot list results."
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
