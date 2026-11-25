---
title: "3commas-api rest-api--schemas--upsertgridbot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/upsertgridbot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--upsertgridbot."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-upsertgridbot-2.md
---

# 3commas-api rest-api--schemas--upsertgridbot

> Source: https://trade.3commas.io/docs/rest-api/schemas/upsertgridbot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--upsertgridbot.

Grid Bot settings. Open API reads the current pair price and calculates the nearest levels and level count from gridPercentStep. Interval grids also use lowPrice and highPrice as borders. The calculated values then pass through the cabinet upsert validation.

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

gridMarketstring

Selects spot or derivative market. Pass it as a query parameter; the body value is ignored.

Possible values: [spot, derivative]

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

## 3commas-api rest-api--schemas--upsertgridbot (continued 1)

Conventional quote-asset amount allocated to the spot grid (USDT in BTC/USDT).

Possible values: >= 0

investmentRefnumber | nullnullable

Conventional base-asset amount allocated to the spot grid (BTC in BTC/USDT).

Possible values: >= 0

amountPerTradenumberrequired

Amount used for each entry order, in amountPerTradeType units.

Possible values: > 0

amountPerTradeTypestringrequired

quote is the pricing asset; Open API converts it to the cabinet unit. The form offers quote or percents.

Possible values: [quote, percents]

amountPerTradeMultipliernumber | nullnullable

Order amount multiplier on derivative exchanges.

Possible values: >= 0.1 and <= 125

Default value: 0.1

leveragenumber | nullnullable

Leverage configured for the bot.

Possible values: >= 1 and <= 125

exchangeLeveragenumber | nullnullable

Leverage setting applied on the exchange.

Possible values: >= 1 and <= 125

signalCodestring | nullnullable

Existing webhook signal code to retain when editing; keep it secret.

startConditionstring

Start immediately, on an indicator, or after a webhook alert.

Possible values: [immediate, indicator, webhook_alert]

signalSourcestring | nullnullable

Signal source for webhook\_alert start condition.

stopConditionstringrequired

Actions to take when the bot stops.

Possible values: [stop_only, stop_and_close_all, stop_and_close_all_and_convert_to_profit_currency]

profitCurrencyTypestringrequired

Asset in which grid profit is kept: base is the traded asset; quote is the pricing asset.

Possible values: [base, quote]

takeProfitnumber | nullnullable

Always an absolute USD ($) amount, including spot pairs quoted in another currency. Stops the bot when total PnL reaches this profit; 10 means $10, not 10%.

Possible values: > 0

takeProfitOrderTypestring

Order type used when taking profit.

Possible values: [market, best_bid_ask_limit]

takeProfitOrderTypeSettings objectnull

stopLossnumber | nullnullable
