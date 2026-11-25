---
title: "3commas-api mcp--tools--edit_trade_strategy"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/mcp/tools/edit_trade_strategy
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api mcp--tools--edit_trade_strategy."
relates_to:
  - by-subject/3commas-api/general/3commas-api-mcp-tools-edit-trade-strategy-2.md
---

# 3commas-api mcp--tools--edit_trade_strategy

> Source: https://trade.3commas.io/docs/mcp/tools/edit_trade_strategy · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api mcp--tools--edit_trade_strategy.

### Description

Based on: /docs/rest-api/patch-strategies-trade

Edit trade strategy configuration on 3Commas.

Use to ask about:

* edit strategy
* update strategy
* edit open position

Prompt example

Set one take profit with portfolio 100%, and price equals entry price + 10% for strategy 69d4cda7f8a9507005e211b5

Prompt example

Remove all take profits

Prompt example

Set stop loss - 10% for 69d4cda1f8a9507005e211b2

Prompt example

Remove stop loss price

Prompt example

set takeProfitBaseOn to "entry order"

### Input Schema

The Input Schema Provided to LLM.

Required: id
