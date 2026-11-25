---
title: "Repainting"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/repainting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Repainting."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting-2.md
---

# Repainting

> Source: https://www.tradingview.com/pine-script-docs/concepts/repainting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Repainting.

## Introduction

We define repainting as: script behavior causing historical vs realtime calculations or plots to behave differently.

Repainting behavior is widespread and many factors can cause it. Following our definition, our estimate is that more than 95% of indicators in existence exhibit some form of repainting behavior. Commony used indicators such as MACD and RSI, for example, show confirmed values on historical bars, but will fluctuate on a realtime, unconfirmed chart bar until it closes. Therefore, they behave differently in historical and realtime states.

Not all repainting behavior is inherently useless or misleading, nor does such behavior prevent knowledgeable traders from using indicators with such behavior. For example, who would think of discrediting a volume profile indicator solely because it updates its values on realtime bars?

## Introduction (cont. 1)

One may encounter any of the following forms of repainting in the scripts they use, depending on what a script's calculations entail:
- Widespread but often acceptable: A script may use values that update with realtime price changes on the unconfirmed bar. For example, if one uses the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable in calculations performed on an open chart bar, its values will reflect the most recent price in the bar. However, the script will only commit a new data point to its historical series once the bar closes. Another common case is using [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to fetch higher-timeframe data on realtime bars, as explained in the [Historical and realtime behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page. As with the unconfirmed chart bar in the chart's timeframe, [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) can track unconfirmed values from a higher-timeframe context on realtime bars, which can lead to repainting after the script restarts its execution. There is often nothing wrong with using such scripts, provided you understand how they work. When electing to use such scripts to issue alerts or trade orders, however, it's important to understand the difference between their realtime and historical behavior and decide for yourself whether it provides utility for your needs.
