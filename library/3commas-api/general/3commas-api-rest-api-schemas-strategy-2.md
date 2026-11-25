---
title: "3commas-api rest-api--schemas--strategy: 3commas-api rest-api--schemas--strategy (continued 2)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/strategy
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--strategy: 3commas-api rest-api--schemas--strategy (continued 2)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-strategy.md
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-strategy-3.md
---

# 3commas-api rest-api--schemas--strategy

> Source: https://trade.3commas.io/docs/rest-api/schemas/strategy · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--strategy: 3commas-api rest-api--schemas--strategy (continued 2).

## 3commas-api rest-api--schemas--strategy (continued 2)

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

Exit trigger emitter.

## 3commas-api rest-api--schemas--strategy (continued 3)

Example: panic_exit

takeProfits object[]

takeProfitBaseOnstring

Take profits price averaging condition.

Possible values: [entry_order, average_price]

Default value: average_price

stopLossnumber | nullnullable

Initial calculated stop-loss price in the pair's quote currency. This may remain null when a stop loss is added later by editing the strategy; use updatedStopLoss for the current trigger price.

Example: 0.25992

updatedStopLossnumber | nullnullable

Current stop-loss trigger price in the pair's quote currency, including later edits and break-even moves. Use this field to display the active stop loss.

Example: 0.25992

stopLossStatusstring

Stop loss trigger state.

Possible values: [not triggered, triggered, completed]

Example: not triggered

stopLossBaseOnstring

Stop loss price averaging condition.

Possible values: [entry_order, average_price]

Default value: entry_order

stopLossMove objectnullable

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

paperTradingboolean

Demo trading or not.

Example: true

createdBystring

From which tool or entrypoint strategy was created.

Possible values: [open_api, terminal, signal_bot, signal_provider_channel]

Example: open_api

timeToLivenumber | nullnullable
