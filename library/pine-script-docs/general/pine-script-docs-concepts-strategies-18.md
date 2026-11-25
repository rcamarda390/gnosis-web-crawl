---
title: "Strategies: ​strategy.entry()​ (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.entry()​ (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-19.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.entry()​ (cont. 4).

## ​strategy.entry()​ (cont. 4)

```
//@version=6
strategy("Pyramiding demo", overlay = true)

//@variable Represents the direction of the entry orders. A value of 1 means long, and -1 means short.
var int direction = 1
//@variable Is `true` once every 25 bars, and `false` otherwise.
bool entryCondition = bar_index % 25 == 0

// Change the `direction` value on every 100th bar.
if bar_index % 100 == 0
    direction *= -1

// Place a market order based on the current `direction` value when the `entryCondition` value is `true`.
if entryCondition
    strategy.entry("Entry", direction == 1 ? strategy.long : strategy.short)

//@variable When the entry condition occurs, is a blue color if the `direction` is 1 and a red color otherwise.
color bgColor = entryCondition ? (direction == 1 ? color.new(color.blue, 80) : color.new(color.red, 80)) : na
// Highlight the chart's background using the `bgColor` value.
bgcolor(bgColor, title = "Order highlight")
```

If we include pyramiding = 4 in the script’s [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, the script can use [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) calls to open up to four trades in the same direction by default. After applying this change to our example script, all the script’s entry orders now result in new trades:

## ​strategy.entry()​ (cont. 5)

```
//@version=6
strategy("Pyramiding demo", overlay = true, pyramiding = 4)

//@variable Represents the direction of the entry orders. A value of 1 means long, and -1 means short.
var int direction = 1
//@variable Is `true` once every 25 bars, and `false` otherwise.
bool entryCondition = bar_index % 25 == 0

// Change the `direction` value on every 100th bar.
if bar_index % 100 == 0
    direction *= -1

// Place a market order based on the current `direction` value when the `entryCondition` value is `true`.
if entryCondition
    strategy.entry("Entry", direction == 1 ? strategy.long : strategy.short)

//@variable When the entry condition occurs, is a blue color if the `direction` is 1 and a red color otherwise.
color bgColor = entryCondition ? (direction == 1 ? color.new(color.blue, 80) : color.new(color.red, 80)) : na
// Highlight the chart's background using the `bgColor` value.
bgcolor(bgColor, title = "Order highlight")
```

NoticeIn some cases, price-based orders from the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command can cause a strategy’s entry count for a position to exceed the specified pyramiding limit. If multiple calls to this command generate [limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [stop](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), or [stop-limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) orders on the same tick, the broker emulator fills each one that the price action triggers, regardless of the specified limit.
