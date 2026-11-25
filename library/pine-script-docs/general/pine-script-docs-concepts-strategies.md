---
title: "Strategies"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-2.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies.

## Introduction

Pine Script® strategies are specialized scripts that simulate trades across historical and realtime bars, allowing users to backtest and forward test their trading systems. Strategy scripts have many of the same capabilities as [indicator](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) scripts, and they provide the ability to place, modify, and cancel hypothetical orders and analyze performance results.

When a script uses the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function as its [declaration statement](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md), it gains access to the strategy.* namespace, which features numerous functions and variables for simulating orders and retrieving essential strategy information. Additionally, the script generates a detailed [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) in a dedicated tab below the chart.

## A simple strategy example

The following script is a simple strategy that simulates entering a long or short position when two moving averages (MAs) cross. If the fast MA crosses over the slow MA, the strategy places a [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) named “Buy” to enter a long position. If the fast MA crosses under the slow MA, it places a market order named “Sell” to open a short position instead:

```
//@version=6
strategy("Simple strategy demo", overlay = true)

//@variable Defines the lengths of the fast and slow moving averages.
int lengthInput = input.int(14, "Base length", minval = 2)

// Calculate a fast MA using the `lengthInput` value and a slow MA using twice that value.
float fastMA = ta.sma(close, lengthInput)
float slowMA = ta.sma(close, lengthInput * 2)

// If the fast MA crosses over the slow MA, place an order to close any short position and enter a long position.
if ta.crossover(fastMA, slowMA)
    strategy.entry("Buy", direction = strategy.long)

// If the fast MA crosses under the slow MA, place an order to close any long position and enter a short position.
if ta.crossunder(fastMA, slowMA)
    strategy.entry("Sell", direction = strategy.short)

// Plot both moving averages for reference.
plot(fastMA, "Fast MA", color.aqua)
plot(slowMA, "Slow MA", color.orange)
```

Note that:
- The [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function call declares that the script is a strategy named “Simple strategy demo” that displays visuals on the main chart pane.
- The [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) function is the command that the script uses to create entry orders and [reverse positions](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). The “Buy” entry order closes any short position and opens a new long position. The “Sell” entry order closes any long position and opens a new short position.
