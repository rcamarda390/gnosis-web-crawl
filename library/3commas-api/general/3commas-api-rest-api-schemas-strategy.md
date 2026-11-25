---
title: "3commas-api rest-api--schemas--strategy"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/strategy
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--strategy."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-strategy-2.md
---

# 3commas-api rest-api--schemas--strategy

> Source: https://trade.3commas.io/docs/rest-api/schemas/strategy · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--strategy.

Trading strategy data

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

Possible values: [fixed, percents]

Example: fixed

portfolionumber

## 3commas-api rest-api--schemas--strategy (continued 1)

Averaged entry portfolio. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

Example: 0.001

fixedAmountnumber

Averaged fixed amount.

Example: 11

initFixedAmountnumber

Initial fixed amount.

Example: 11

initFixedAmountSymbolstring

contracts - trade amount provided in contracts. Only for futures/swap markets.
percents - trade amount provided in portfolio percents ratio. Range: (0; 1] -> from 0% to 100%.
$ - trade amount provided in $.
quote - trade amount provided in Exchange quote currency.
base - trade amount provided in Exchange base currency.

Possible values: [quote, base, $, percents, contracts]

Example: $

amountMultipliernumber

Entry amount multiplier.

Example: 1

leveragenumber

Leverage reference.

Example: 1

initialLeveragenumber

Initial leverage reference.

Example: 1

totalEntryAmountnumber

Entry orders amount sum.

Example: 404

totalExitAmountnumber

Exit orders amount sum.

Example: 404

totalEntryCostnumber

Entry orders cost sum.

Example: 110.8984

totalExitCostnumber

Exit orders cost sum.

Example: 110.8436

totalEntryVolumenumber

Entry orders $ cents volume sum.

Example: 11089

totalExitVolumenumber

Exit orders $ cents volume sum.

Example: 11083

totalEntryCommissionnumber

Entry orders amount commission sum.

Example: 0.1616

totalExitCommissionnumber

Exit orders amount commission sum.

Example: 0.1616

totalEntryCommissionCostnumber

Entry orders cost commission sum.

Example: 0.04435936

totalExitCommissionCostnumber

Exit orders cost commission sum.

Example: 0.04433744

totalEntryCommissionVolumenumber

Entry orders commission sum in $.

Example: 0.04435936

totalExitCommissionVolumenumber

Exit orders commission sum in $.

Example: 0.04433744

totalProfitLossnumber

Commission included Profit/Loss in $ basis points. (1 Basis Point = 0.0001$)

Example: -1256

weightedProfitLossnumber | nullnullable

Resolved ROI percentage.

Example: -0.00117163

currentPositionnumber
