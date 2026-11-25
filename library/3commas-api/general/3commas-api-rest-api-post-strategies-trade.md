---
title: "3commas-api rest-api--post-strategies-trade"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/post-strategies-trade
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--post-strategies-trade."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-post-strategies-trade-2.md
---

# 3commas-api rest-api--post-strategies-trade

> Source: https://trade.3commas.io/docs/rest-api/post-strategies-trade · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--post-strategies-trade.

Permissions: strategy:write

Weight: 1

```
POST

## https://trade.3commas.io/open_api/strategies/trade
```

Add new trading strategy

## Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

* application/json

## Bodyrequired

New trade request data.

clientIdstring | nullnullable

Provided by user unique strategy identifier.

Possible values: >= 32 characters and <= 64 characters, Value must match regular expression ^[~=\-a-zA-Z0-9]+$

Example: mega-omega~client-id-1773735061000

exchangeCodestringrequired

Exchange code.

Example: BINANCE

pairCodestringrequired

Exchange market identifier.

Example: ETHUSDT

profiles object[]required

profilesCodesstring[]deprecated

Deprecated and rejected. Use profiles with code and optional multiplier.

Possible values: >= 1

sidestringrequired

Entry order side.

Possible values: [long, short]

Example: long

orderTypestringrequired

Entry order type

Possible values: [market, limit, best_bid_ask_limit]

Example: limit

orderTypeSettings objectnullable

takeProfitOrderTypestring

Take Profit order type

Possible values: [market, best_bid_ask_limit]

Example: market

stopLossOrderTypestring

Stop Loss order type

Possible values: [market, best_bid_ask_limit]

Example: market

pricenumber | nullnullable

Entry order price.

Required for limit order

Example: 1234.56

timeToLivenumber | nullnullable

Limit order time in force value in minutes.

Required for limit order

Possible values: >= 5 and <= 20160

Example: 60

amountPerTradenumberrequired

Initial entry trade amount value.

Possible values: > 0

Example: 100

amountPerTradeTypestringrequired

contracts - trade amount provided in contracts. Only for futures/swap markets.
percents - trade amount provided in portfolio percents ratio. Range: (0; 1] -> from 0% to 100%.
$ - trade amount provided in $.
quote - trade amount provided in Exchange quote currency.
base - trade amount provided in Exchange base currency.

Possible values: [quote, base, $, percents, contracts]

Example: base

amountPerTradeMultipliernumber | nullnullabledeprecated

Deprecated and rejected. Set multiplier separately for each item in profiles.

Possible values: >= 0.1 and <= 125

leveragenumber | nullnullable
