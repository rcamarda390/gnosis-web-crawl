---
title: "3commas-api rest-api--patch-strategies-trade"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/patch-strategies-trade
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--patch-strategies-trade."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-patch-strategies-trade-2.md
---

# 3commas-api rest-api--patch-strategies-trade

> Source: https://trade.3commas.io/docs/rest-api/patch-strategies-trade · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--patch-strategies-trade.

Permissions: strategy:write

Weight: 10

```
PATCH

## https://trade.3commas.io/open_api/strategies/:id/edit
```

Edit trading strategy.
This endpoint allows to edit specific trade fields if it is possible due to trade state.
You can provide only those fieldsets that you want to edit, no need to pass whole edit object.

## Path Parameters

id stringrequired

Strategy id or clientId.

Examples:

+ Example 1
+ Example 2

Example: 69b90c95d669b08f54756bd1

## Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

* application/json

## Bodyrequired

Edit trade request data.

oneOf

+ EditClassicStrategy
+ EditDcaStrategy

takeProfitOrderTypestring

Take Profit order type

Possible values: [market, best_bid_ask_limit]

Example: market

takeProfits object[]

takeProfitBaseOnstring

Take profits price averaging condition.

Possible values: [entry_order, average_price]

stopLossOrderTypestring

Stop Loss order type

Possible values: [market, best_bid_ask_limit]

Example: market

stopLossPricenumber | nullnullable

Stop Loss trigger strict price.
\* LONG trade range: (0; Last Price)
\* SHORT trade range: (Last Price; +Inf)

Possible values: > 0

Example: 123.21

stopLossBaseOnstring

Stop loss price averaging condition.

Possible values: [entry_order, average_price]

stopLossMovePricenumber | nullnullable

Move to break-even trigger strict price.
\* LONG trade range: (Entry Price; +Inf)
\* SHORT trade range: (0; Entry Price)

Cannot be null when Execute Price provided

Possible values: > 0

Example: 125.67

stopLossMoveExecutePricenumber | nullnullable

Move to break-even strict price.
\* LONG trade range: (0; stopLossMovePrice)
\* SHORT trade range: (stopLossMovePrice; +Inf)

Possible values: > 0

Example: 124.5

trailingStopActivationnumber | nullnullable

Activation price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

Possible values: > 0

Example: 0.02

trailingStopExecutenumber | nullnullable

Execute price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

Possible values: > 0

Example: 0.01

reduceOnlyboolean

Reduce only for exits. No effect for spot strategies.

placeConditionalOrdersOnExchangeboolean

Exit conditional orders are placed directly on the exchange.
Supported on BYBIT-SWAP (USDT-M) and BINANCE-FUTURES (USDT-M).
Ignored for DCA and for best_bid_ask_limit exits.
