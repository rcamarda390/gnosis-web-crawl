---
title: "3commas-api mcp--tools--cancel_strategy"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/cancel_strategy
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--cancel_strategy."
relates_to:
---

# 3commas-api mcp--tools--cancel_strategy

> Source: https://trade.3commas.io/docs/mcp/tools/cancel_strategy · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--cancel_strategy.

### Description

Cancel a trading strategy on 3Commas.

This action will cancel an existing strategy and may stop active orders.

Use to ask about:

* cancel a strategy
* stop a trade
* abort a position before execution

Prompt example

Cancel strategy 12345

Prompt example

Stop my trade mega-omega~client-id-123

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
        "description": "Strategy ID or clientId of the strategy to cancel."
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
