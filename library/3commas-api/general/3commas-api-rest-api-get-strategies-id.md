---
title: "3commas-api rest-api--get-strategies-id"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/get-strategies-id
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--get-strategies-id."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-get-strategies-id-2.md
---

# 3commas-api rest-api--get-strategies-id

> Source: https://trade.3commas.io/docs/rest-api/get-strategies-id · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--get-strategies-id.

Permissions: strategy:read

Weight: 1

```
GET

## https://trade.3commas.io/open_api/strategies/:id
```

Find trading strategy by id or clientId

## Request

### Path Parameters

id stringrequired

Strategy id or clientId.

Examples:

+ Example 1
+ Example 2

Example: 69b90c95d669b08f54756bd1

### Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

## Responses

* 200
* 401
* 404
* 405
* 429
* 500

Returns trading strategy data.

Response Headers

* application/json

* Schema
* Example (auto)

Schema

strategyIdstring

Unique strategy identification.

Example: 69b90c95d669b08f54756bd1

typeboolean

Strategy entry order side.
true ⇒ SHORT
false ⇒ LONG

Example: false

clientIdstring | nullnullable

Provided by user unique strategy identifier.

Possible values: >= 32 characters and <= 64 characters, Value must match regular expression ^[~=\-a-zA-Z0-9]+$

Example: mega-omega~client-id-1773735061000

statusstring

Strategy state.

Possible values: [new, entered, completed, canceled, cancelling, panic_exited, panic_exiting, unlinked, failed]

Example: entered

orderTypestring

Entry order type

Possible values: [market, limit, best_bid_ask_limit]

Example: limit

orderTypeSettings objectnullable

takeProfitOrderTypestring

Take Profit order type

Possible values: [market, best_bid_ask_limit]

Example: market

takeProfitOrderTypeSettings objectnullable

stopLossOrderTypestring

Stop Loss order type

Possible values: [market, best_bid_ask_limit]

Example: market

stopLossOrderTypeSettings objectnullable

strategyGroupTypestring

Strategy group.

Possible values: [classic, dca]

Example: classic

pricenumber

Entry reference price in the pair quote currency (legacy base). Before a fill it is the planned entry price; after fills it is recalculated from filled profile entry prices weighted by their USD entry volumes, including DCA/scale-in fills. It is not the current market price.

Example: 0.2745

lastPricenumber | nullnullable

Last price.

Example: 0.2744

exchange object

pairstring

Market symbol.

Example: ADAUSDT

pairTypestring

Market type. (future describes swap and futures markets)

Possible values: [spot, future]

Example: future

pairSymbolsobject

Market currencies.

Example: {"base":"ADA","quote":"USDT"}

portfolioTypestring

Initial amount calculated by portfolio or fixed amount provided.
