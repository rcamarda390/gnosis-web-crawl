---
title: "3commas-api rest-api--schemas--apiprofile"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/schemas/apiprofile
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--schemas--apiprofile."
relates_to:
---

# 3commas-api rest-api--schemas--apiprofile

> Source: https://trade.3commas.io/docs/rest-api/schemas/apiprofile · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--apiprofile.

ApiProfile — REST API

```
{
  "exchange": {
    "code": "BINANCE",
    "name": "BINANCE-SPOT"
  },
  "code": "1234abcde",
  "masterCode": "432yhffazgd1234abcde",
  "status": "active",
  "name": "My-API-Account",
  "demo": false,
  "balance": {
    "assets": {
      "USDT": {
        "free": 314.14,
        "used": 0,
        "total": 314.14
      }
    },
    "collateral": {
      "free": 314.14,
      "used": 0,
      "total": 314.14
    }
  }
}
```
