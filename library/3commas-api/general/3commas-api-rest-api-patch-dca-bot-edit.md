---
title: "3commas-api rest-api--patch-dca-bot-edit"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/patch-dca-bot-edit
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--patch-dca-bot-edit."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-patch-dca-bot-edit-2.md
---

# 3commas-api rest-api--patch-dca-bot-edit

> Source: https://trade.3commas.io/docs/rest-api/patch-dca-bot-edit · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--patch-dca-bot-edit.

Permissions: dca\_bot:write

Weight: 10

```
PATCH

## https://trade.3commas.io/open_api/dca_bots/:code/edit
```

Edit your DCABot with the complete cabinet upsert payload. The bot must belong to the authenticated trader.

## Path Parameters

code stringrequired

DCABot code returned by findMany.

## Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

* application/json

## Bodyrequired

namestringrequired

Name shown in the cabinet.

Example: My DCA Bot

exchangeCodestringrequired

Enabled exchange code.

Example: BINANCE

pairsCodesstring[]required

Trading pair codes on the selected exchange.

Possible values: >= 1

Example: ["BTCUSDT"]

profilesCodesstring[]required

API profile codes for the selected exchange.

Possible values: >= 1

Example: ["my-profile-code"]

dcaTradingTypestringrequired

Trade long, short or both directions.

Possible values: [long, short, both]

amountPerTradenumberrequired

Amount used for each entry order, in amountPerTradeType units.

Possible values: > 0

amountPerTradeTypestring

Unit of amountPerTrade. base is BTC and quote is USDT in BTC/USDT; Open API converts these to cabinet units. Spot: base, quote, $, percents. Derivative: quote, $, percents.

Possible values: [base, quote, $, percents]

amountPerTradeMultipliernumber | nullnullable

Order amount multiplier on derivative exchanges.

Possible values: >= 0.1 and <= 125

Default value: 0.1

orderTypestring

Entry order type. Limit is available when the account permits limit entries.

Possible values: [market, limit, best_bid_ask_limit]

orderTypeSettings objectnull

entrySignalConditionstring

immediate starts without an indicator; indicator requires one to five distinct indicators. immediate cannot be combined with dcaTradingType both.

Possible values: [immediate, indicator]

indicators object[]

advancedIndicatorsboolean

true uses supplied RSI/MACD/BB periods, thresholds, conditions and triggers; false applies server defaults. price\_change.priceDeviation is always required.

Default value: false

extraOrderCountintegerrequired

Maximum entry orders including the initial entry; 5 permits the entry and four extra orders.

Possible values: >= 1 and <= 30

extraOrderDeviationnumberrequired

Price spacing before an extra order, as a fraction (0.8% = 0.008). Long orders follow falling prices; Short orders follow rising prices.

Possible values: >= 0.001 and <= 0.2
