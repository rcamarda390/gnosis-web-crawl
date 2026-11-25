---
title: "3commas-api rest-api--schemas--market"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/market
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--market."
relates_to:
---

# 3commas-api rest-api--schemas--market

> Source: https://trade.3commas.io/docs/rest-api/schemas/market · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--market.

Supported market data

codestring

Exchange market identifier.

Example: ETHUSDT

viewSymbolstring

Exchange market human readable symbol.

Example: ETH/USDT

expiryinteger | nullnullable

UTC timestamp in milliseconds of market expiration.

Example: null

askfloat | nullnullable

Market ticker ask price

Example: 1.4872

bidfloat | nullnullable

Market ticker bid price

Example: 1.4872

lastfloat | nullnullable

Market ticker last price

Example: 1.4872

currencies object

typestring

Market type.
spot - spot market.
future - futures/swap market.

Possible values: [spot, future]

Example: spot

Market — REST API

```
{
  "code": "ETHUSDT",
  "viewSymbol": "ETH/USDT",
  "expiry": null,
  "ask": 1.4872,
  "bid": 1.4872,
  "last": 1.4872,
  "currencies": {
    "base": "ETH",
    "quote": "USDT"
  },
  "type": "spot"
}
```
