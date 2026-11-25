---
title: "3commas-api rest-api--post-dca-bot-create: Bodyrequired (cont. 1)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/post-dca-bot-create
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--post-dca-bot-create: Bodyrequired (cont. 1)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-post-dca-bot-create.md
  - by-subject/3commas-api/general/3commas-api-rest-api-post-dca-bot-create-3.md
---

# 3commas-api rest-api--post-dca-bot-create

> Source: https://trade.3commas.io/docs/rest-api/post-dca-bot-create · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--post-dca-bot-create: Bodyrequired (cont. 1).

## Bodyrequired (cont. 1)

extraOrderVolumeMultipliernumberrequired

Scales successive extra-order sizes. The first extra order receives it in Order Averaging mode; Position Averaging starts with the initial size.

Possible values: >= 0.1 and <= 10

extraOrderDeviationMultipliernumberrequired

Scales successive extra-order price spacing. Order Averaging applies it to the first extra order; Position Averaging starts with unmultiplied spacing.

Possible values: >= 0.1 and <= 10

extraOrderCostAveragingstring | nullnullable

Conventional asset used as the amount reference: base keeps the traded-asset quantity (BTC in BTC/USDT); quote keeps its cost (USDT). Exchange rules round final orders.

Possible values: [base, quote, null]

extraOrderTypestring | nullnullable

market waits until price crosses the calculated level, then submits at the current price; limit places a resting order at that level, including the first extra order immediately after entry.

Possible values: [market, limit, null]

applyDcaForFirstSafetyOrderboolean

UI DCA mode: true = Order Averaging, applying size and spacing multipliers to the first extra order; false = Position Averaging, starting that order with the initial size and unmultiplied spacing.

Default value: false

takeProfits object[]required

takeProfitBaseOnstring

Price used as the base for take-profit targets.

Possible values: [entry_order, average_price]

Default value: average_price

takeProfitOrderTypestring

Order type used to take profit.

Possible values: [market, best_bid_ask_limit]

takeProfitOrderTypeSettings objectnull

stopLossnumber | nullnullable

Price loss that triggers stop loss, as a fraction (2% = 0.02). Minimum 0.01% (send 0.0001).

Possible values: >= 0.0001

stopLossBaseOnstring

Price used as the base for stop loss.

Possible values: [entry_order, average_price]

Default value: entry_order

stopLossOrderTypestring

Order type used to execute stop loss.

Possible values: [market, best_bid_ask_limit]

stopLossOrderTypeSettings objectnull

## Bodyrequired (cont. 2)

stopLossMovenumber | nullnullable

Favorable price move from entry that triggers a one-time stop-loss update when monitored: Long rises, Short falls. Send a fraction (2% = 0.02).

Possible values: > 0

stopLossMoveExecutenumber | nullnullable

New stop-loss price relative to entry: Long adds this fraction, Short subtracts it. If omitted, move to current average entry price; when set, it must be below stopLossMove.

trailingStopActivationnumber | nullnullable

Favorable price move that activates trailing stop, as a fraction (2% = 0.02).

Possible values: > 0

trailingStopExecutenumber | nullnullable

Trailing-stop price distance after activation, as a fraction (2% = 0.02).

Possible values: > 0

priceDeviationnumber | nullnullable

Limit-entry price distance from the last price, as a fraction.

Possible values: > 0

maxOpenPositionsinteger | nullnullable

Maximum positions this bot may keep open at once.

Possible values: >= 1

leveragenumber | nullnullable

Leverage configured for the bot.

Possible values: >= 1 and <= 125

exchangeLeveragenumber | nullnullable

Leverage setting applied on the exchange.

Possible values: >= 1 and <= 125

maxRequiredAmountstring | nullnullable

Client-side required-amount estimate stored with the bot.
