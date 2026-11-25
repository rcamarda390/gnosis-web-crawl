---
title: "3commas-api rest-api--schemas--editdcastrategy"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/editdcastrategy
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--editdcastrategy."
relates_to:
---

# 3commas-api rest-api--schemas--editdcastrategy

> Source: https://trade.3commas.io/docs/rest-api/schemas/editdcastrategy · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--editdcastrategy.

EditDcaStrategy — REST API

```
{
  "takeProfitOrderType": "market",
  "takeProfits": [
    {
      "portfolio": 0.5,
      "price": 133.33
    },
    {
      "portfolio": 0.5,
      "price": 144.44
    }
  ],
  "takeProfitBaseOn": "entry_order",
  "stopLossOrderType": "market",
  "stopLossPrice": 123.21,
  "stopLossBaseOn": "entry_order",
  "stopLossMovePrice": 125.67,
  "stopLossMoveExecutePrice": 124.5,
  "trailingStopActivation": 0.02,
  "trailingStopExecute": 0.01,
  "reduceOnly": true,
  "extraOrderCount": 3,
  "extraOrderDeviation": 0.002,
  "extraOrderVolumeMultiplier": 1.25,
  "extraOrderDeviationMultiplier": 1.15
}
```
