---
title: "3commas-api rest-api--schemas--upsertdcabot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/upsertdcabot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--upsertdcabot."
relates_to:
---

# 3commas-api rest-api--schemas--upsertdcabot

> Source: https://trade.3commas.io/docs/rest-api/schemas/upsertdcabot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--upsertdcabot.

UpsertDcaBot — REST API

```
{
  "name": "My DCA Bot",
  "exchangeCode": "BINANCE",
  "pairsCodes": [
    "BTCUSDT"
  ],
  "profilesCodes": [
    "my-profile-code"
  ],
  "dcaTradingType": "long",
  "amountPerTrade": 20,
  "amountPerTradeType": "quote",
  "orderType": "market",
  "entrySignalCondition": "immediate",
  "applyDcaForFirstSafetyOrder": false,
  "extraOrderCount": 20,
  "extraOrderDeviation": 0.008,
  "extraOrderVolumeMultiplier": 1,
  "extraOrderDeviationMultiplier": 1.2,
  "extraOrderCostAveraging": "base",
  "takeProfits": [
    {
      "priceDeviation": 0.02,
      "portfolio": 1
    }
  ],
  "leverage": 1,
  "advancedIndicators": false
}
```
