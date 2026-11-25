---
title: "3commas-api mcp--tools--place_strategy_trade"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/place_strategy_trade
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--place_strategy_trade."
relates_to:
  - by-subject/3commas-api/general/3commas-api-mcp-tools-place-strategy-trade-2.md
---

# 3commas-api mcp--tools--place_strategy_trade

> Source: https://trade.3commas.io/docs/mcp/tools/place_strategy_trade · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--place_strategy_trade.

### Description

Based on: /docs/rest-api/post-strategies-trade

Create and start a new trading strategy on 3Commas.

Use to ask about:

* open a position
* start a trade
* go long / short
* execute a trade now

Prompt example

Open a new long position for ETHUSDT pair. Use my Binance-Futues Papaer Account on 3Commas.
The amount per trade should be 100 USDT.

Prompt example

Open a new long position for ETHUSDT pair. Use my Binance-Futues Papaer Account on 3Commas.
The amount per trade should be 100 USDT. Set portfolio for take profit 100%, price deviation 10%.
For stop loss price deviation 3%

### Input Schema

The Input Schema Provided to LLM.

Required: exchangeCode, pairCode, profiles, side, orderType, amountPerTrade, amountPerTradeType
