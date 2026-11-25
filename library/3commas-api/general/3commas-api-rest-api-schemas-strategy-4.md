---
title: "3commas-api rest-api--schemas--strategy: 3commas-api rest-api--schemas--strategy (continued 5)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/strategy
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--strategy: 3commas-api rest-api--schemas--strategy (continued 5)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-strategy.md
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-strategy-3.md
---

# 3commas-api rest-api--schemas--strategy

> Source: https://trade.3commas.io/docs/rest-api/schemas/strategy · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--strategy: 3commas-api rest-api--schemas--strategy (continued 5).

## 3commas-api rest-api--schemas--strategy (continued 5)

```
{
  "strategyId": "69b90c95d669b08f54756bd1",
  "type": false,
  "clientId": "mega-omega~client-id-1773735061000",
  "status": "entered",
  "orderType": "limit",
  "orderTypeSettings": null,
  "takeProfitOrderType": "market",
  "takeProfitOrderTypeSettings": null,
  "stopLossOrderType": "market",
  "stopLossOrderTypeSettings": null,
  "strategyGroupType": "classic",
  "price": 0.2745,
  "lastPrice": 0.2744,
  "exchange": {
    "code": "BINANCE"
  },
  "pair": "ADAUSDT",
  "pairType": "future",
  "pairSymbols": {
    "base": "ADA",
    "quote": "USDT"
  },
  "portfolioType": "fixed",
  "portfolio": 0.001,
  "fixedAmount": 11,
  "initFixedAmount": 11,
  "initFixedAmountSymbol": "$",
  "amountMultiplier": 1,
  "leverage": 1,
  "initialLeverage": 1,
  "totalEntryAmount": 404,
  "totalExitAmount": 404,
  "totalEntryCost": 110.8984,
  "totalExitCost": 110.8436,
  "totalEntryVolume": 11089,
  "totalExitVolume": 11083,
  "totalEntryCommission": 0.1616,
  "totalExitCommission": 0.1616,
  "totalEntryCommissionCost": 0.04435936,
  "totalExitCommissionCost": 0.04433744,
  "totalEntryCommissionVolume": 0.04435936,
  "totalExitCommissionVolume": 0.04433744,
  "totalProfitLoss": -1256,
  "weightedProfitLoss": -0.00117163,
  "currentPosition": -0.1132654,
  "createdAt": "2026-03-05T09:10:02+02:00",
  "updatedAt": "2026-03-05T09:15:35+02:00",
  "enteredAt": "2026-03-05T09:10:03+02:00",
  "extraOrderCount": 3,
  "extraOrderDeviation": 0.002,
  "extraOrderVolumeMultiplier": 1.25,
  "extraOrderDeviationMultiplier": 1.15,
  "extraOrderCostAveraging": "base",
  "applyDcaForFirstSafetyOrder": false,
  "extraOrderType": null,
  "extraOrderCompletedCount": 2,
  "exitTriggeredOrder": "panic_exit",
  "takeProfits": [
    {
      "price": 0.2747,
      "status": "not triggered",
      "portfolio": 0.5,
      "hasExecutionErrors": false
    }
  ],
  "takeProfitBaseOn": "average_price",
  "stopLoss": 0.25992,
  "updatedStopLoss": 0.25992,
  "stopLossStatus": "not triggered",
  "stopLossBaseOn": "entry_order",
  "stopLossMove": {
    "price": null,
    "executePrice": null,
    "status": "not triggered",
    "triggeredAt": null
  },
  "trailingStopActivation": 0.02,
  "trailingStopExecute": 0.01,
  "reduceOnly": true,
  "keepPositionOpen": true,
  "placeConditionalOrdersOnExchange": false,
  "paperTrading": true,
  "createdBy": "open_api",
  "timeToLive": null,
  "precision": {
    "base": 8,
    "quote": 8,
    "price": 4,
    "amount": 0,
    "origin": {
      "base": 1e-8,
      "price": 0.0001,
      "quote": 1e-8,
      "amount": 1
    }
  },
  "highestReachedPrice": {
    "price": 0.2746,
    "timestamp": 1772694803007
  },
  "lowestReachedPrice": {
    "price": 0.2735,
    "timestamp": 1772694610722
  },
  "exitTrigger": {
    "code": "cabinet_panic_exit",
    "createdAt": "2026-03-05T09:15:42+02:00",
    "details": {}
  },
  "entryTrigger": {
    "code": "cabinet_market_enter",
    "createdAt": "2026-03-05T09:15:42+02:00",
    "details": {}
  },
  "creationTrigger": {
    "code": "open_api_strategy_trade",
    "createdAt": "2026-03-05T09:15:42+02:00",
    "details": {}
  },
  "trader": {
    "id": 2
  },
  "signalBot": {
    "code": "ffasw123vas",
    "name": "Mega-Omega-Signal-Bot-1234",
    "isMultiplePair": false,
    "fixedOrderAmountSymbol": "$"
  },
  "profileStrategies": [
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
  ]
}
```
