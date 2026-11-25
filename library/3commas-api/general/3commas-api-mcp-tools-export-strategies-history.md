---
title: "3commas-api mcp--tools--export_strategies_history"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/export_strategies_history
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--export_strategies_history."
relates_to:
---

# 3commas-api mcp--tools--export_strategies_history

> Source: https://trade.3commas.io/docs/mcp/tools/export_strategies_history · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--export_strategies_history.

### Description

Based on: /docs/rest-api/get-strategies-history

Get export of historical trading strategies from 3Commas (last 3 months only).

Warning

Returns a download url to get JSON file with exported strategies within the last 3 months.

Warning

Recently finished strategies are moved to history after at least 2 minutes.
If a recently completed, canceled, or otherwise finished strategy is missing from history,
please wait a few minutes and try again.

Warning

Strategies opened manually through the Terminal are not accessible via the MCP.

Use to ask about:

* full trading history export
* complete strategy analysis
* analysis across all strategies
* exporting all strategies
* exact dataset analysis
* deep performance analysis

Supports filtering by:

* exchanges (exchange codes like BINANCE, BINANCE\_DELIVERY, OKEX, BYBIT)
* apiProfiles (specific API profile IDs)
* statuses (completed, canceled, panic exited, unlinked, failed)

Prompt example

Export my strategies history for further analytics

Prompt example

Show my total profit and loss for 3 month on Binance

### Input Schema

The Input Schema Provided to LLM.

## 3commas-api mcp--tools--export_strategies_history (continued 1)

```
{
  "inputSchema": {
    "type": "object",
    "properties": {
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
        "description": "Optional array of statuses to filter by. Example: ['panic_exited', 'completed']. If omitted or empty ([]), all statuses will be included."
      }
    },
    "additionalProperties": false
  }
}
```

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* Description
* Input Schema
