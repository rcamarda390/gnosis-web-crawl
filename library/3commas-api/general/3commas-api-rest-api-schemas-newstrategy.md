---
title: "3commas-api rest-api--schemas--newstrategy"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/newstrategy
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--newstrategy."
relates_to:
---

# 3commas-api rest-api--schemas--newstrategy

> Source: https://trade.3commas.io/docs/rest-api/schemas/newstrategy · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--newstrategy.

New trading strategy data

strategyIdstring

Unique strategy identification.

Example: 69b90c95d669b08f54756bd1

clientIdstring | nullnullable

Provided by user unique strategy identifier.

Possible values: >= 32 characters and <= 64 characters, Value must match regular expression ^[~=\-a-zA-Z0-9]+$

Example: mega-omega~client-id-1773735061000

statusstring

Strategy state.

Possible values: [new, entered, completed, canceled, cancelling, panic_exited, panic_exiting, unlinked, failed]

Example: new

NewStrategy — REST API

```
{
  "strategyId": "69b90c95d669b08f54756bd1",
  "clientId": "mega-omega~client-id-1773735061000",
  "status": "new"
}
```
