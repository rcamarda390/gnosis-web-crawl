---
title: "3commas-api rest-api--schemas--signalbot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/signalbot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--signalbot."
relates_to:
---

# 3commas-api rest-api--schemas--signalbot

> Source: https://trade.3commas.io/docs/rest-api/schemas/signalbot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--signalbot.

Signal Bot fields returned by the cabinet bot serializer. Entry and exit settings depend on its alert format.

idinteger

codestring

signalCodestring

Webhook signal code. Keep it secret.

namestring | nullnullable

timestring

statusstring

Possible values: [active, exit_only, disabled]

exchangesobject

property name\*any

Signal Bot fields returned by the cabinet bot serializer. Entry and exit settings depend on its alert format.

SignalBot — REST API

```
{
  "id": 0,
  "code": "string",
  "signalCode": "string",
  "name": "string",
  "time": "string",
  "status": "active",
  "exchanges": {}
}
```
