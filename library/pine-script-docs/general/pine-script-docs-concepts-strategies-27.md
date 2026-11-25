---
title: "Strategies: ​strategy.exit()​ (cont. 13)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.exit()​ (cont. 13)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-28.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.exit()​ (cont. 13).

## ​strategy.exit()​ (cont. 13)

#### Exits for multiple entries

A single call to the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command can generate exit orders for more than one entry in an open position, depending on the call’s from_entry value.

If an open position consists of two or more entries with the same ID, a single [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call that uses the ID as the from_entry argument places exit orders for every corresponding entry created before or on the bar where the call occurs.

For example, the following script periodically calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command on two consecutive bars to enter and add to a long position. Both calls use "buy" as the id argument. After creating the second entry order, the script calls the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command once with "buy" as its from_entry argument to generate separate exit orders for each trade with that entry ID. When the market price reaches the takeProfit or stopLoss value, the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills two exit orders and closes the position:

## ​strategy.exit()​ (cont. 14)

```
//@version=6
strategy("Exits for entries with the same ID demo", overlay = true, behind_chart = false, pyramiding = 2)

//@variable The take-profit price for exit commands.
var float takeProfit = na
//@variable The stop-loss price for exit commands.
var float stopLoss   = na

//@variable Is `true` on two consecutive bars in 100-bar cycles, and `false` otherwise.
bool buyCondition = math.min(bar_index % 100, math.max(bar_index - 1, 0) % 100) == 0

if buyCondition
    // Place a "buy" market order to enter a trade.
    strategy.entry("buy", strategy.long)
    // Calculate exits after a trade is open.
    if strategy.opentrades == 1
        // Update the `takeProfit` and `stopLoss` values.
        takeProfit := close * 1.01
        stopLoss   := close * 0.99
        // Place exit orders to close both "buy" trades.
        strategy.exit("exit", "buy", limit = takeProfit, stop = stopLoss)

// Set the `takeProfit` and `stopLoss` values to `na` after both trades close.
if ta.change(strategy.closedtrades) == 2
    takeProfit := na
    stopLoss   := na

// Plot the `takeProfit` and `stopLoss` values.
plot(takeProfit, "TP", color.green, style = plot.style_circles)
plot(stopLoss,   "SL", color.red,   style = plot.style_circles)
```

A single [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call can also generate exit orders for all entries in an open position, irrespective of entry ID, if it does not include a from_entry argument.
