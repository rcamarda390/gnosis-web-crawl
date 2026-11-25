---
title: "3commas-api mcp--tools--get_strategy"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_strategy
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_strategy."
relates_to:
---

# 3commas-api mcp--tools--get_strategy

> Source: https://trade.3commas.io/docs/mcp/tools/get_strategy · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_strategy.

### Description

Based on: /docs/rest-api/get-strategies-id

Get a trading strategy from 3Commas by ID or clientId.

Returns detailed information about a specific strategy, including its status and parameters.

Use to ask about:

* a specific strategy
* strategy status
* strategy details
* check a trade or position by ID

Prompt example

Show strategy 12345

Prompt example

Check my trade status mega-omega~client-id-123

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
        "description": "Strategy ID or clientId"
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
