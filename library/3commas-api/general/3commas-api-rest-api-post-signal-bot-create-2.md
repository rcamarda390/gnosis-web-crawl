---
title: "3commas-api rest-api--post-signal-bot-create: Bodyrequired (cont. 1)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/post-signal-bot-create
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--post-signal-bot-create: Bodyrequired (cont. 1)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-post-signal-bot-create.md
  - by-subject/3commas-api/general/3commas-api-rest-api-post-signal-bot-create-3.md
---

# 3commas-api rest-api--post-signal-bot-create

> Source: https://trade.3commas.io/docs/rest-api/post-signal-bot-create · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--post-signal-bot-create: Bodyrequired (cont. 1).

## Bodyrequired (cont. 1)

Maximum capital in US dollar cents.

Possible values: >= 1

amountPerTradenumber

Saved entry amount for message alerts only, in amountPerTradeType units. base\_json and advanced\_json take entry amounts from each signal; editing this field does not change those bots.

Possible values: >= 0

amountPerTradeTypestring

Unit of the message-alert entry amount. For one spot pair: base (BTC in BTC/USDT), quote (USDT), or percents. For one derivative pair: quote, contracts, or percents. For multiple pairs: $ or percents. Open API converts these to cabinet units.

Possible values: [base, quote, contracts, $, percents]

orderTypestring

Entry order type.

Possible values: [market, limit, best_bid_ask_limit]

orderTypeSettings objectnull

limitOrderPriceTypestring | nullnullable

Ticker price used as the limit-order reference: bid, ask or last.

Possible values: [bid, ask, last, null]

limitOrderPriceDeviationnumber | nullnullable

Distance from the reference price for a limit entry order.

Possible values: > 0

limitOrderPriceDeviationTypestring | nullnullable

Price deviation in the quote currency or as a percentage fraction; quote is converted to the cabinet base unit.

Possible values: [quote, percents, null]

timeToLiveinteger | nullnullable

Order lifetime in minutes.

Possible values: >= 5 and <= 20160

takeProfits object[]

takeProfitBaseOnstring

Price used as the base for take-profit targets.

Possible values: [entry_order, average_price]

Default value: average_price

takeProfitOrderTypestring

Order type used to take profit.

Possible values: [market, best_bid_ask_limit]

takeProfitOrderTypeSettings objectnull

stopLossnumber | nullnullable

Stop loss as a fraction; minimum 0.01% (send 0.0001).

Possible values: >= 0.0001

stopLossBaseOnstring

Price used as the base for stop loss.

Possible values: [entry_order, average_price]

Default value: entry_order

stopLossOrderTypestring

Order type used to execute stop loss.

Possible values: [market, best_bid_ask_limit]

## Bodyrequired (cont. 2)

stopLossOrderTypeSettings objectnull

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

reduceOnlyboolean

Restrict orders to reducing the position; required for base\_json and message alerts.

keepPositionOpenboolean

Keep monitoring a position without take profit or stop loss; required for base\_json and message alerts.

placeConditionalOrdersOnExchangeboolean

Place conditional exit orders on the exchange; required for base\_json and message alerts.

extraOrderCountinteger | nullnullable

Maximum entry orders including the initial entry; 5 permits the entry and four extra orders.

Possible values: >= 1 and <= 30

extraOrderDeviationnumber | nullnullable

Price spacing before an extra order, as a fraction (0.8% = 0.008). Long orders follow falling prices; Short orders follow rising prices.

Possible values: >= 0.001 and <= 0.2

extraOrderVolumeMultipliernumber | nullnullable

Scales successive extra-order sizes. The first extra order receives it in Order Averaging mode; Position Averaging starts with the initial size.

Possible values: >= 0.1 and <= 10

extraOrderDeviationMultipliernumber | nullnullable

Scales successive extra-order price spacing. Order Averaging applies it to the first extra order; Position Averaging starts with unmultiplied spacing.

Possible values: >= 0.1 and <= 10
