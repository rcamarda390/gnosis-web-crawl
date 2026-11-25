---
title: "3commas-api rest-api--schemas--profilestrategy"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/profilestrategy
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--profilestrategy."
relates_to:
---

# 3commas-api rest-api--schemas--profilestrategy

> Source: https://trade.3commas.io/docs/rest-api/schemas/profilestrategy · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--profilestrategy.

ProfileStrategy — REST API

```
{
  "profileStrategyId": "69b90c95d669b08f54756bd1",
  "status": "entered",
  "entryPrice": 0.2745,
  "exitPrice": 0.2744,
  "profile": {
    "name": "My-API-Account",
    "code": "1234abcde"
  },
  "initialEntryAmount": 404,
  "multiplier": 1,
  "amount": 404,
  "exitAmount": 404,
  "cost": 110.8984,
  "totalExitCost": 110.8436,
  "entryVolume": 11089,
  "exitVolume": 11083,
  "entryCommission": 0.1616,
  "exitCommission": 0.1616,
  "entryCommissionCost": 0.04435936,
  "exitCommissionCost": 0.04433744,
  "entryCommissionUSD": 0.04435936,
  "exitCommissionUSD": 0.04433744,
  "profitLoss": -1256,
  "exitPnl": -369,
  "info": "Order#[69a92d9ea76468fbb286b4b0] completed",
  "errorTransKey": null,
  "partialFill": 1,
  "trailingStopActivationPrice": null,
  "trailingStopExecutePrice": null,
  "issues": {},
  "buyOrders": [
    {
      "orderId": "69a92d9ea76468fbb286b4b0",
      "type": false,
      "initTradeType": "market",
      "tradeType": "market",
      "orderTypeSettings": null,
      "orderGroup": "entry",
      "status": "opened",
      "createdAt": "2026-03-05T09:10:02+02:00",
      "updatedAt": "2026-03-05T09:10:02+02:00",
      "price": 0.2744,
      "amount": 404,
      "cost": 110.8984,
      "volume": 11089,
      "commission": 0.1616,
      "commissionCost": 0.04435936,
      "commissionUSD": 0.04433744,
      "triggeredBy": "entry",
      "errorTransKey": null,
      "errorMessage": null
    }
  ],
  "sellOrders": []
}
```
