---
title: "3commas-api rest-api--schemas--upsertdcabot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/upsertdcabot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--upsertdcabot."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-upsertdcabot-2.md
---

# 3commas-api rest-api--schemas--upsertdcabot

> Source: https://trade.3commas.io/docs/rest-api/schemas/upsertdcabot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--upsertdcabot.

Complete DCABot settings. Edit uses the same full upsert payload as create. Exactly one take-profit target with a positive priceDeviation is required. Indicator, entry order, and other exit fields depend on the selected modes.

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

## 3commas-api rest-api--schemas--upsertdcabot (continued 1)

Possible values: >= 1 and <= 30

extraOrderDeviationnumberrequired

Price spacing before an extra order, as a fraction (0.8% = 0.008). Long orders follow falling prices; Short orders follow rising prices.

Possible values: >= 0.001 and <= 0.2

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
