---
title: "3commas-api mcp--tools--get_live_strategies"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_live_strategies
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_live_strategies."
relates_to:
---

# 3commas-api mcp--tools--get_live_strategies

> Source: https://trade.3commas.io/docs/mcp/tools/get_live_strategies · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_live_strategies.

### Description

Based on: /docs/rest-api/get-strategies-live

Get live trading strategies from 3Commas.

This returns active and recent strategies from the Cabinet Positions page,
sorted by creation time (newest first).

Warning

Strategies opened manually through the Terminal are not accessible via the MCP.

Use to ask about:

* List active trading strategies and open positions.
* Check new, entered, cancelling, or panic exiting strategies.
* Find existing strategies before closing, canceling,
  modifying, or reversing them.
* Identify strategies associated with specific exchanges
  or connected API profiles.

Filters:

* exchanges: filter by exchange codes (e.g., BINANCE, BYBIT)
* apiProfiles: filter by specific account/profile IDs
* statuses: filter by strategy status (new, entered, cancelling, panic\_exiting)

Prompt example

Get live strategies

Prompt example

Get BINANCE open strategies

### Input Schema

The Input Schema Provided to LLM.

## 3commas-api mcp--tools--get_live_strategies (continued 1)

```
{
  "inputSchema": {
    "type": "object",
    "properties": {
      "page": {
        "type": "integer",
        "minimum": 1,
        "description": "Page number to fetch. Start with 1. If continuing pagination, use the next_page value from the previous response. Do NOT pass next_page directly."
      },
      "limit": {
        "type": "integer",
        "minimum": 1,
        "maximum": 100,
        "description": "Number of strategies to return (1–100). Use smaller values for concise responses."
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
        "description": "Optional array of API profile IDs / codes (e.g. ['fkjf309e2wdqdq','312ewfdasasd']). If omitted or empty ([]), all API profiles will be included."
      },
      "statuses": {
        "type": "array",
        "maxItems": 4,
        "uniqueItems": true,
        "items": {
          "type": "string",
          "enum": [
            "new",
            "entered",
            "cancelling",
            "panic_exiting"
          ]
        },
        "description": "Optional array of statuses to filter by. Example: ['new', 'entered']. If omitted or empty ([]), all statuses will be included."
      }
    },
    "required": [],
    "additionalProperties": false
  }
}
```

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* Description
* Input Schema
