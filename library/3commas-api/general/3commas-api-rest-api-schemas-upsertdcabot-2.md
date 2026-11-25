---
title: "3commas-api rest-api--schemas--upsertdcabot: 3commas-api rest-api--schemas--upsertdcabot (continued 2)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/upsertdcabot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--upsertdcabot: 3commas-api rest-api--schemas--upsertdcabot (continued 2)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-upsertdcabot.md
---

# 3commas-api rest-api--schemas--upsertdcabot

> Source: https://trade.3commas.io/docs/rest-api/schemas/upsertdcabot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--upsertdcabot: 3commas-api rest-api--schemas--upsertdcabot (continued 2).

## 3commas-api rest-api--schemas--upsertdcabot (continued 2)

Price used as the base for stop loss.

Possible values: [entry_order, average_price]

Default value: entry_order

stopLossOrderTypestring

Order type used to execute stop loss.

Possible values: [market, best_bid_ask_limit]

stopLossOrderTypeSettings objectnull

stopLossMovenumber | nullnullable

Favorable price move from entry that triggers a one-time stop-loss update when monitored: Long rises, Short falls. Send a fraction (2% = 0.02).

Possible values: > 0

stopLossMoveExecutenumber | nullnullable

New stop-loss price relative to entry: Long adds this fraction, Short subtracts it. If omitted, move to current average entry price; when set, it must be below stopLossMove.

trailingStopActivationnumber | nullnullable

Favorable price move that activates trailing stop, as a fraction (2% = 0.02).

Possible values: > 0

trailingStopExecutenumber | nullnullable

Trailing-stop price distance after activation, as a fraction (2% = 0.02).

Possible values: > 0

priceDeviationnumber | nullnullable

Limit-entry price distance from the last price, as a fraction.

Possible values: > 0

maxOpenPositionsinteger | nullnullable

Maximum positions this bot may keep open at once.

Possible values: >= 1

leveragenumber | nullnullable

Leverage configured for the bot.

Possible values: >= 1 and <= 125

exchangeLeveragenumber | nullnullable

Leverage setting applied on the exchange.

Possible values: >= 1 and <= 125

maxRequiredAmountstring | nullnullable

Client-side required-amount estimate stored with the bot.

UpsertDcaBot — REST API

## 3commas-api rest-api--schemas--upsertdcabot (continued 3)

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
