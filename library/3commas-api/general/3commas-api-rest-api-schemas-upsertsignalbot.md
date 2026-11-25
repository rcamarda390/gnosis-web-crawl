---
title: "3commas-api rest-api--schemas--upsertsignalbot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/upsertsignalbot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--upsertsignalbot."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-schemas-upsertsignalbot-2.md
---

# 3commas-api rest-api--schemas--upsertsignalbot

> Source: https://trade.3commas.io/docs/rest-api/schemas/upsertsignalbot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--upsertsignalbot.

Complete Signal Bot settings. Edit uses the same full upsert payload as create. Entry, exit and DCA fields apply to base\_json and message alerts; message alerts also use amountPerTrade and amountPerTradeType. advanced\_json uses only the common bot fields.

namestringrequired

Name shown in the cabinet.

Example: My Signal Bot

aboutstring | nullnullable

Optional description shown with the bot.

timestringrequired

Signal timeframe, for example 5M.

Example: 5M

exchanges objectrequired

multipleEntriesbooleanrequired

Allow repeated same-side entries for a pair; when false, an existing same-side position blocks another entry.

dynamicPairbooleanrequired

Uses the pair named by each signal when the brand enables Dynamic pair. If the brand does not offer this feature, true is rejected.

swingTradebooleanrequired

An opposite Enter Long or Enter Short alert can close or reverse the position; ordinary Exit Long and Exit Short alerts are disabled in this mode.

maxOpenPositionsnumber | nullnullable

Maximum positions this bot may keep open at once.

alertSettingsTypestringrequired

Alert body format: message sends a plain-text action code and uses the bot's saved amount; base\_json sends JSON with code, required amountPerTrade and amountPerTradeType for entry; advanced\_json sends JSON with code and trading settings. GET /open\_api/signal\_bots/{code}/alerts returns a webhook URL and matching body examples for this bot. trading\_view\_strategy uses its strategy JSON template.

Possible values: [message, base_json, advanced_json]

signalSourcestringrequired

## 3commas-api rest-api--schemas--upsertsignalbot (continued 1)

Webhook source in the URL /bot/{signalSource}. Default brand: trading\_view, trading\_view\_strategy, take\_profit\_com, runbot, custom, other; 3Commas: trading\_view, trading\_view\_strategy, custom, other. GET /open\_api/signal\_bots/{code}/alerts returns the full URL and action codes. Post the selected alert body to that external URL; custom requires an approved source IP. The webhook accepts a signal asynchronously; HTTP success is not an order fill.

Example: trading_view

simulateSignalstringdeprecated

Default side used by the cabinet's signal simulation control.

Possible values: [long, short, wait]

Default value: wait

maxCapitalUsdCentsinteger | nullnullable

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
