---
title: "3commas-api rest-api--post-strategies-trade: Bodyrequired (cont. 1)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/post-strategies-trade
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--post-strategies-trade: Bodyrequired (cont. 1)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-post-strategies-trade.md
  - by-subject/3commas-api/general/3commas-api-rest-api-post-strategies-trade-3.md
---

# 3commas-api rest-api--post-strategies-trade

> Source: https://trade.3commas.io/docs/rest-api/post-strategies-trade · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--post-strategies-trade: Bodyrequired (cont. 1).

## Bodyrequired (cont. 1)

Shared leverage reference for all selected API profiles. Does not change the exchange leverage setting.

Possible values: >= 1 and <= 125

Default value: 1

extraOrderCountinteger | nullnullable

Entry order + DCA orders total count.

Possible values: >= 1 and <= 30

Example: 3

extraOrderDeviationnumber | nullnullable

DCA order price deviation.

Possible values: >= 0.001 and <= 0.2

Example: 0.002

extraOrderVolumeMultipliernumber | nullnullable

DCA order volume multiplier.

Possible values: >= 0.1 and <= 10

Example: 1.25

extraOrderDeviationMultipliernumber | nullnullable

DCA order price deviation multiplier.

Possible values: >= 0.1 and <= 10

Example: 1.15

extraOrderCostAveragingstring | nullnullable

DCA orders cost averaging.
null ⇒ Based on exchange preferences
base ⇒ Fixed coin amount (Each DCA order buys the same amount of the asset (e.g., 0.01 ETH). Order cost varies with price.).
quote ⇒ Fixed order value (Each DCA order uses the same amount of quote currency (e.g., $20). Coin amount varies with price.).

Possible values: [base, quote, null]

Default value: null

applyDcaForFirstSafetyOrderboolean

DCA mode
true ⇒ Order averaging (Apply amount multiplier from first DCA extra order)
false ⇒ Position averaging (First DCA extra order has the same amount as entry order)

Default value: false

takeProfits object[]

takeProfitBaseOnstring

Take profits price averaging condition.

Possible values: [entry_order, average_price]

Default value: average_price

stopLossnumber | nullnullable

Trigger price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

Possible values: > 0

Example: 0.05

stopLossPricenumber | nullnullable

Trigger strict price.

Possible values: > 0

Example: 123.21

stopLossBaseOnstring

Stop loss price averaging condition.

Possible values: [entry_order, average_price]

Default value: entry_order

stopLossMovenumber | nullnullable

## Bodyrequired (cont. 2)

Move to break-even trigger price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

Possible values: > 0

Example: 0.01

stopLossMoveExecutenumber | nullnullable

Move to break-even price deviation. In hundredth percentage. Range: (-1; stopLossMove).

Example: -0.005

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

Default value: true

keepPositionOpenboolean

Keep my position open. Effects only spot strategies without exit conditions.

Default value: true

placeConditionalOrdersOnExchangeboolean

Exit conditional orders are placed directly on the exchange.
Supported on BYBIT-SWAP (USDT-M) and BINANCE-FUTURES (USDT-M).
Ignored for DCA and for best_bid_ask_limit exits.

Default value: false

## Responses

* 200
* 400
* 401
* 405
* 429
* 500

New trade successfully created.

Response Headers

* application/json

* Schema
* Example (auto)

Schema

result object

#### Authorization: X-API-Key

```
name: X-API-Keytype: apiKeyin: headerdescription: HMAC authentication API Keyexample: your_api_key
```

```
name: X-Signaturetype: apiKeyin: headerdescription: HMAC authentication Secret Keyexample: your_secret_key
```

```
name: X-Timestamptype: apiKeyin: headerdescription: HMAC authentication UNIX Timestamp in millisecondsexample: unix_timestamp_in_milliseconds
```

* nodejs
* php
* rust
* python

* AXIOS
* NATIVE
* REQUEST
* UNIREST
