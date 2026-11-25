---
title: "3commas-api rest-api--post-grid-bot-create: Bodyrequired (cont. 1)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/post-grid-bot-create
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--post-grid-bot-create: Bodyrequired (cont. 1)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-post-grid-bot-create.md
  - by-subject/3commas-api/general/3commas-api-rest-api-post-grid-bot-create-3.md
---

# 3commas-api rest-api--post-grid-bot-create

> Source: https://trade.3commas.io/docs/rest-api/post-grid-bot-create · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--post-grid-bot-create: Bodyrequired (cont. 1).

## Bodyrequired (cont. 1)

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

Always an absolute USD ($) amount, including spot pairs quoted in another currency. Stops the bot when selected PnL reaches this loss; 10 means a loss of $10.

Possible values: > 0

stopLossPnlCompareTypestring

Choose USD-valued total (realized plus unrealized) or unrealized PnL for the absolute stopLoss threshold.

Possible values: [total, unrealized]

Default value: total

trailingStopActivationnumber | nullnullable

## Bodyrequired (cont. 2)

Always an absolute USD ($) amount. The selected PnL must reach this peak before the bot-level trailing stop activates.

Possible values: > 0

trailingStopExecutenumber | nullnullable

Always an absolute USD ($) amount. The bot-level trailing stop triggers after the selected PnL drops this far from its peak.

Possible values: > 0

trailingStopPnlCompareTypestring

Choose USD-valued total or unrealized PnL for the absolute trailing-stop peak and drop thresholds.

Possible values: [total, unrealized]

Default value: total

strategyProfitConditionstring

Exit each grid position by take profit or trailing stop.

Possible values: [take_profit, trailing_stop]

Default value: take_profit

strategyStopLossFixedPercentRationumber | nullnullable

Fixed stop-loss distance for each grid position, as a fraction.

Possible values: > 0

stopOnOutOfGridboolean

Stop the bot when price leaves an Interval grid.

Default value: false

pumpProtectionboolean

Classic grid: use market entries instead of resting limits. Two-way grid: when crossing a level from below, enter Long only; from above, enter Short only. This does not guarantee protection from a pump or dump.

Default value: false

pumpProtectionOrderTypestring

For two-way pump-protected entries, choose market or limit. In classic mode, pumpProtection itself selects market entries.

Possible values: [market, limit]

Default value: market

maxRequiredAmountstring | nullnullable

Client-side required-amount estimate stored with the bot.

indicators objectnull

## Responses

* 200
* 401
* 405
* 429
* 500

Grid Bot saved through the cabinet upsert flow.

* application/json

* Schema
* Example (auto)

Schema

result object

#### Authorization: X-API-Key

```
name: X-API-Keytype: apiKeyin: headerdescription: HMAC authentication API Keyexample: your_api_key
```

```
name: X-Signaturetype: apiKeyin: headerdescription: HMAC authentication Secret Keyexample: your_secret_key
```

```
name: X-Timestamptype: apiKeyin: headerdescription: HMAC authentication UNIX Timestamp in millisecondsexample: unix_timestamp_in_milliseconds
```

* nodejs
* php
* rust
* python

* AXIOS
* NATIVE
* REQUEST
* UNIREST
