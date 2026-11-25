---
title: "3commas-api rest-api--patch-signal-bot-edit"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/patch-signal-bot-edit
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--patch-signal-bot-edit."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-patch-signal-bot-edit-2.md
---

# 3commas-api rest-api--patch-signal-bot-edit

> Source: https://trade.3commas.io/docs/rest-api/patch-signal-bot-edit · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--patch-signal-bot-edit.

Permissions: signal\_bot:write

Weight: 10

```
PATCH

## https://trade.3commas.io/open_api/signal_bots/:code/edit
```

Update your Signal Bot using the complete cabinet upsert payload. The bot must belong to the authenticated trader.

## Path Parameters

code stringrequired

Signal Bot code returned by create or findMany.

## Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

* application/json

## Bodyrequired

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

Webhook source in the URL /bot/{signalSource}. Default brand: trading\_view, trading\_view\_strategy, take\_profit\_com, runbot, custom, other; 3Commas: trading\_view, trading\_view\_strategy, custom, other. GET /open\_api/signal\_bots/{code}/alerts returns the full URL and action codes. Post the selected alert body to that external URL; custom requires an approved source IP. The webhook accepts a signal asynchronously; HTTP success is not an order fill.

Example: trading_view

simulateSignalstringdeprecated

Default side used by the cabinet's signal simulation control.

Possible values: [long, short, wait]

Default value: wait

maxCapitalUsdCentsinteger | nullnullable
