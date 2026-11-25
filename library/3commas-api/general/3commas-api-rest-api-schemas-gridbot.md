---
title: "3commas-api rest-api--schemas--gridbot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/gridbot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--gridbot."
relates_to:
---

# 3commas-api rest-api--schemas--gridbot

> Source: https://trade.3commas.io/docs/rest-api/schemas/gridbot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--gridbot.

Grid Bot fields returned by the cabinet grid serializer.

idinteger

codestring

namestring | nullnullable

statusstring

Possible values: [awaiting_start_signal, active, stopped_with_unrealized, stopped]

exchangeobject

pairobject

profilesobject[]

property name\*any

Grid Bot fields returned by the cabinet grid serializer.

GridBot — REST API

```
{
  "id": 0,
  "code": "string",
  "name": "string",
  "status": "awaiting_start_signal",
  "exchange": {},
  "pair": {},
  "profiles": [
    {}
  ]
}
```
