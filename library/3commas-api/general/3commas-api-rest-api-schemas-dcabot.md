---
title: "3commas-api rest-api--schemas--dcabot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/dcabot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--dcabot."
relates_to:
---

# 3commas-api rest-api--schemas--dcabot

> Source: https://trade.3commas.io/docs/rest-api/schemas/dcabot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--dcabot.

DCABot fields returned by the cabinet bot serializer.

idinteger

codestring

namestring | nullnullable

statusstring

Possible values: [active, paused, paused_with_unrealized]

exchangeobject

pairsobject[]

property name\*any

DCABot fields returned by the cabinet bot serializer.

DcaBot — REST API

```
{
  "id": 0,
  "code": "string",
  "name": "string",
  "status": "active",
  "exchange": {},
  "pairs": [
    {}
  ]
}
```
