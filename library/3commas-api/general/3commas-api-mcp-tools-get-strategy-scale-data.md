---
title: "3commas-api mcp--tools--get_strategy_scale_data"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/get_strategy_scale_data
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--get_strategy_scale_data."
relates_to:
---

# 3commas-api mcp--tools--get_strategy_scale_data

> Source: https://trade.3commas.io/docs/mcp/tools/get_strategy_scale_data · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--get_strategy_scale_data.

Based on: /docs/rest-api/get-strategies-id-scale

Get available balances, position amounts and ticker data before scaling a strategy on 3Commas. Pass the strategy id or clientId. The response has availableBalances keyed by API profile code and ticker (exchange, last, precision, baseCurrency, refCurrency, contractSize, inverse). Each profile has name, balances keyed by asset with free, used, total, optional usd/percents, and positionInAmountPerTrades with available $, contracts, base, quote or BTC amounts. For scale-in compare the requested amount with each profile's free balance in the matching asset; for scale-out compare it with each profile's remaining position in the selected unit. Scientific base is conventional base asset (BTC in BTC/USDT) and maps to legacy request ref; scientific quote is conventional quote asset (USDT) and maps to legacy request base. Null position values mean no calculable amount.

Required permission: strategy:write.

### Input Schema

```
{
  "type": "object",
  "properties": {
    "id": {
      "type": "string",
      "minLength": 1,
      "description": "Strategy ID or clientId."
    }
  },
  "required": [
    "id"
  ],
  "additionalProperties": false
}
```

* Input Schema
