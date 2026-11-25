---
title: "3commas-api mcp--tools--get_strategies_history"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_strategies_history
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_strategies_history."
relates_to:
---

# 3commas-api mcp--tools--get_strategies_history

> Source: https://trade.3commas.io/docs/mcp/tools/get_strategies_history · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_strategies_history.

### Description

Based on: /docs/rest-api/get-strategies-history

Deprecated

Use export\_strategies\_history tool instead.

Get historical trading strategies from 3Commas (last 3 months only).

Returns a list of strategies with their current or final status within the last 3 months.

Warning

This tool is intended for browsing, recent activity lookup, and small filtered lookups.
For deep analysis on big dataset use export\_strategies\_history tool.

Use to ask about:

* browse strategy history
* show recent strategies
* inspect recent trading activity
* list completed strategies
* list canceled strategies
* check strategy statuses
* inspect one page of strategy history

Supports filtering by:

* exchanges (exchange codes like BINANCE, BINANCE\_DELIVERY, OKEX, BYBIT)
* apiProfiles (specific API profile IDs)
* statuses (new, entered, completed, canceled, cancelling, panic exited, panic exiting, unlinked, failed)

Prompt example

List recent completed strategies on Bybit

Prompt example

Get recent strategies on Binance Futures

### Input Schema

The Input Schema Provided to LLM.

## 3commas-api mcp--tools--get_strategies_history (continued 1)

```
{
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": {
        "type": "integer",
        "minimum": 1,
        "description": "Optional. Page number (default 1). Use next_page from previous response to load more results"
      },
      "limit": {
        "type": "integer",
        "minimum": 1,
        "maximum": 100,
        "description": "Optional. Number of strategies to return (max 100, default 30). Limit 30 is preferred."
      },
      "exchanges": {
        "type": "array",
        "maxItems": 100,
        "uniqueItems": true,
        "items": {
          "type": "string",
          "minLength": 1,
          "maxLength": 255
        },
        "description": "Optional array of exchange codes (e.g. ['BINANCE','BINANCE_FUTURES','BYBIT']). If omitted or empty ([]), all exchanges will be included."
      },
      "apiProfiles": {
        "type": "array",
        "maxItems": 100,
        "uniqueItems": true,
        "items": {
          "type": "string",
          "minLength": 4,
          "maxLength": 255
        },
        "description": "Optional array of API profile IDs / codes (e.g. ['142fs3ddd','2efsdfssdf','3565fdgsfs']). If omitted or empty ([]), all API profiles will be included."
      },
      "statuses": {
        "type": "array",
        "maxItems": 5,
        "uniqueItems": true,
        "items": {
          "type": "string",
          "enum": [
            "completed",
            "canceled",
            "panic_exited",
            "unlinked",
            "failed"
          ]
        },
        "description": "Optional array of statuses to filter by. Example: ['completed', 'canceled']. If omitted or empty ([]), all statuses will be included."
      }
    },
    "additionalProperties": false
  }
}
```

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* Description
* Input Schema
