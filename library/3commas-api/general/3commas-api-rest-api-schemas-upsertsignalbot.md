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
---

# 3commas-api rest-api--schemas--upsertsignalbot

> Source: https://trade.3commas.io/docs/rest-api/schemas/upsertsignalbot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--schemas--upsertsignalbot.

UpsertSignalBot — REST API

```
{
  "name": "My Signal Bot",
  "time": "5M",
  "exchanges": {
    "BINANCE": {
      "profiles": [
        {
          "code": "my-profile-code",
          "multiplier": 1
        }
      ],
      "pairsCodes": [
        "BTCUSDT"
      ],
      "leverage": 1,
      "leverageBy": "value"
    }
  },
  "multipleEntries": false,
  "dynamicPair": false,
  "swingTrade": false,
  "alertSettingsType": "advanced_json",
  "signalSource": "trading_view"
}
```
