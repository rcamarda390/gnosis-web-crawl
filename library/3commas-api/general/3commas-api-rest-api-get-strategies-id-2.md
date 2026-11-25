---
title: "3commas-api rest-api--get-strategies-id: Responses (cont. 1)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/get-strategies-id
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--get-strategies-id: Responses (cont. 1)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-get-strategies-id.md
  - by-subject/3commas-api/general/3commas-api-rest-api-get-strategies-id-3.md
---

# 3commas-api rest-api--get-strategies-id

> Source: https://trade.3commas.io/docs/rest-api/get-strategies-id · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--get-strategies-id: Responses (cont. 1).

## Responses (cont. 1)

Possible values: [fixed, percents]

Example: fixed

portfolionumber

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

## Responses (cont. 2)

currentPositionnumber

Price PnL in percentage points, not position size: 5 means +5%. While open, approximately (lastPrice - price) / price × 100 for Long, reversed for Short; the monitor may compare bid, ask or last. This value alone does not give position value or total USD PnL.

Example: -0.1132654

createdAtstring

Strategy created at. (Datetime in RFC3339 string format)

Example: 2026-03-05T09:10:02+02:00

updatedAtstring

Strategy last updated at. (Datetime in RFC3339 string format)

Example: 2026-03-05T09:15:35+02:00

enteredAtstring

Strategy entered at. (Datetime in RFC3339 string format)

Example: 2026-03-05T09:10:03+02:00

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

extraOrderTypestring

Extra order type

Possible values: [null]

extraOrderCompletedCountnumber | nullnullable

Number of completed DCA orders.

Example: 2

exitTriggeredOrderstring
