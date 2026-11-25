---
title: "3commas-api rest-api--schemas--upsertgridbot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/upsertgridbot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--upsertgridbot."
relates_to:
---

# 3commas-api rest-api--schemas--upsertgridbot

> Source: https://trade.3commas.io/docs/rest-api/schemas/upsertgridbot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--upsertgridbot.

UpsertGridBot — REST API

```
{
  "name": "My Grid Bot",
  "exchangeCode": "BINANCE",
  "pairCode": "BTCUSDT",
  "profilesCodes": [
    "my-profile-code"
  ],
  "gridMarket": "spot",
  "gridType": "interval",
  "gridMethod": "classic",
  "gridTradingType": "long",
  "midPrice": 0,
  "highPrice": 0,
  "lowPrice": 0,
  "gridPercentStep": 0,
  "investmentBase": 0,
  "investmentRef": 0,
  "amountPerTrade": 0,
  "amountPerTradeType": "quote",
  "amountPerTradeMultiplier": 0.1,
  "leverage": 0,
  "exchangeLeverage": 0,
  "signalCode": "string",
  "startCondition": "immediate",
  "signalSource": "string",
  "stopCondition": "stop_only",
  "profitCurrencyType": "base",
  "takeProfit": 0,
  "takeProfitOrderType": "market",
  "takeProfitOrderTypeSettings": "Unknown Type: object,null",
  "stopLoss": 0,
  "stopLossPnlCompareType": "total",
  "trailingStopActivation": 0,
  "trailingStopExecute": 0,
  "trailingStopPnlCompareType": "total",
  "strategyProfitCondition": "take_profit",
  "strategyStopLossFixedPercentRatio": 0,
  "stopOnOutOfGrid": false,
  "pumpProtection": false,
  "pumpProtectionOrderType": "market",
  "maxRequiredAmount": "string",
  "indicators": "Unknown Type: object,null"
}
```
