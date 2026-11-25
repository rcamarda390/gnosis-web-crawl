---
title: "3commas-api mcp--tools--place_strategy_market_enter"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/place_strategy_market_enter
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--place_strategy_market_enter."
relates_to:
---

# 3commas-api mcp--tools--place_strategy_market_enter

> Source: https://trade.3commas.io/docs/mcp/tools/place_strategy_market_enter · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--place_strategy_market_enter.

### Description

Enter a LIMIT trading strategy at market price on 3Commas.

This action will immediately execute the strategy's entry orders using a market order,
opening a real position on the exchange.

Use to ask about:

* enter a strategy immediately
* execute entry orders now
* skip waiting for limit entry and open position at market
* start a strategy instantly

Prompt example

Market enter strategy id3242342

### Input Schema

The Input Schema Provided to LLM.

Required: id

```
{
  "inputSchema": {
    "type": "object",
    "properties": {
      "id": {
        "type": "string",
        "minLength": 4,
        "maxLength": 255,
        "description": "Strategy ID or clientId."
      }
    },
    "required": [
      "id"
    ],
    "additionalProperties": false
  }
}
```

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* Description
* Input Schema
