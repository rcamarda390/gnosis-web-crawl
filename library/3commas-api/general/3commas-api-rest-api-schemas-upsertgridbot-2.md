---
title: "3commas-api rest-api--schemas--upsertgridbot: 3commas-api rest-api--schemas--upsertgridbot (continued 2)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/upsertgridbot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--upsertgridbot: 3commas-api rest-api--schemas--upsertgridbot (continued 2)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-upsertgridbot.md
---

# 3commas-api rest-api--schemas--upsertgridbot

> Source: https://trade.3commas.io/docs/rest-api/schemas/upsertgridbot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--upsertgridbot: 3commas-api rest-api--schemas--upsertgridbot (continued 2).

## 3commas-api rest-api--schemas--upsertgridbot (continued 2)

Always an absolute USD ($) amount, including spot pairs quoted in another currency. Stops the bot when selected PnL reaches this loss; 10 means a loss of $10.

Possible values: > 0

stopLossPnlCompareTypestring

Choose USD-valued total (realized plus unrealized) or unrealized PnL for the absolute stopLoss threshold.

Possible values: [total, unrealized]

Default value: total

trailingStopActivationnumber | nullnullable

Always an absolute USD ($) amount. The selected PnL must reach this peak before the bot-level trailing stop activates.

Possible values: > 0

trailingStopExecutenumber | nullnullable

Always an absolute USD ($) amount. The bot-level trailing stop triggers after the selected PnL drops this far from its peak.

Possible values: > 0

trailingStopPnlCompareTypestring

Choose USD-valued total or unrealized PnL for the absolute trailing-stop peak and drop thresholds.

Possible values: [total, unrealized]

Default value: total

strategyProfitConditionstring

Exit each grid position by take profit or trailing stop.

Possible values: [take_profit, trailing_stop]

Default value: take_profit

strategyStopLossFixedPercentRationumber | nullnullable

Fixed stop-loss distance for each grid position, as a fraction.

Possible values: > 0

stopOnOutOfGridboolean

Stop the bot when price leaves an Interval grid.

Default value: false

pumpProtectionboolean

Classic grid: use market entries instead of resting limits. Two-way grid: when crossing a level from below, enter Long only; from above, enter Short only. This does not guarantee protection from a pump or dump.

Default value: false

pumpProtectionOrderTypestring

For two-way pump-protected entries, choose market or limit. In classic mode, pumpProtection itself selects market entries.

Possible values: [market, limit]

Default value: market

maxRequiredAmountstring | nullnullable

Client-side required-amount estimate stored with the bot.

indicators objectnull

UpsertGridBot — REST API

## 3commas-api rest-api--schemas--upsertgridbot (continued 3)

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
