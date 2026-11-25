---
title: "3commas-api rest-api--patch-grid-bot-edit"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/patch-grid-bot-edit
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--patch-grid-bot-edit."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-patch-grid-bot-edit-2.md
---

# 3commas-api rest-api--patch-grid-bot-edit

> Source: https://trade.3commas.io/docs/rest-api/patch-grid-bot-edit · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--patch-grid-bot-edit.

Permissions: grid\_bot:write

Weight: 10

```
PATCH

## https://trade.3commas.io/open_api/grid_bots/:code/edit
```

Edit your Grid Bot with the full settings payload, except for the initial price and grid levels calculated by Open API from the current pair price. The bot must belong to the authenticated trader.

## Path Parameters

code stringrequired

Grid Bot code returned by create or findMany.

## Query Parameters

gridMarket stringrequired

Possible values: [spot, derivative]

Grid market used by the cabinet upsert handler. Must match the selected exchange.

## Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

* application/json

## Bodyrequired

namestringrequired

Name shown in the cabinet.

Example: My Grid Bot

exchangeCodestringrequired

Enabled exchange code.

Example: BINANCE

pairCodestringrequired

Trading pair code on the selected exchange.

Example: BTCUSDT

profilesCodesstring[]required

API profile codes for the selected exchange.

Possible values: >= 1

Example: ["my-profile-code"]

gridTypestringrequired

Grid size mode: bounded Interval or expanding Infinite.

Possible values: [interval, infinite]

gridMethodstringrequired

Execution method: classic or two-way.

Possible values: [classic, two_way]

gridTradingTypestringrequired

Trade direction selected in the Grid Bot form.

Possible values: [long, short, neutral, two_way]

midPricenumberrequired

Price separating long and short grid orders. Match the cabinet calculation: Interval Long uses highPrice, Interval Short uses lowPrice, Interval Neutral uses (highPrice + lowPrice) / 2. Infinite Long uses 10000000000, Infinite Short uses 0 (the server-side sentinel), and Infinite Neutral uses the current last price. For Two-way, use the selected middle price from the grid setup; do not use 0 as a generic missing value.

Possible values: >= 0

highPricenumber | nullnullable

Upper price boundary for an Interval grid.

Possible values: > 0

lowPricenumber | nullnullable

Lower price boundary for an Interval grid.

Possible values: > 0

gridPercentStepnumberrequired

Grid step as a fraction (1% = 0.01). Open API uses it with the server's current pair price to calculate grid levels.

Possible values: > 0

investmentBasenumber | nullnullable

Conventional quote-asset amount allocated to the spot grid (USDT in BTC/USDT).

Possible values: >= 0

investmentRefnumber | nullnullable

Conventional base-asset amount allocated to the spot grid (BTC in BTC/USDT).

Possible values: >= 0

amountPerTradenumberrequired

Amount used for each entry order, in amountPerTradeType units.

Possible values: > 0

amountPerTradeTypestringrequired
