---
title: "Strategies: ​strategy.exit()​ (cont. 15)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.exit()​ (cont. 15)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-29.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.exit()​ (cont. 15).

## ​strategy.exit()​ (cont. 15)

Below, we changed the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) instance in the above script to create an entry order with a distinct ID on each call, and we removed the from_entry argument from the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call. Because this script version does not specify the entries to which the exit orders apply, the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call creates orders for every trade in the position:

```
//@version=6
strategy("Exits for entries with different IDs demo", overlay = true, behind_chart = false, pyramiding = 2)

//@variable The take-profit price for exit commands.
var float takeProfit = na
//@variable The stop-loss price for exit commands.
var float stopLoss   = na

//@variable Is `true` on two consecutive bars in 100-bar cycles, and `false` otherwise.
bool buyCondition = math.min(bar_index % 100, math.max(bar_index - 1, 0) % 100) == 0

if buyCondition
    // Place a long market order with a *unique ID*.
    strategy.entry("buy" + str.tostring(strategy.opentrades + strategy.closedtrades), strategy.long)
    // Calculate exits after a trade is open.
    if strategy.opentrades == 1
        // Update the `takeProfit` and `stopLoss` values.
        takeProfit := close * 1.01
        stopLoss   := close * 0.99
        // Place exit orders for *all* entries in the position, irrespective of ID.
        strategy.exit("exit", limit = takeProfit, stop = stopLoss)

// Set the `takeProfit` and `stopLoss` values to `na` after both trades close.
if ta.change(strategy.closedtrades) == 2
    takeProfit := na
    stopLoss   := na

// Plot the `takeProfit` and `stopLoss` values.
plot(takeProfit, "TP", color.green, style = plot.style_circles)
plot(stopLoss,   "SL", color.red,   style = plot.style_circles)
```

## ​strategy.exit()​ (cont. 16)

It’s crucial to note that a call to [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) without a from_entry argument persists and creates exit orders for all open trades in a position, regardless of when the entries occur. This behavior can affect strategies that manage positions with multiple entries or exits. If a strategy has an open position and calls [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) on any bar without specifying a from_entry ID, it generates exit orders for each entry created before or on that bar, and it continues to generate exit orders for subsequent entries after that bar until the position closes.

Let’s explore this behavior and how it works. The script below calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to create a long entry order on each bar within a user-specified time range. It also calls the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command without a from_entry argument on only one bar within that range to generate exit orders for every entry in the open position. The exit command uses a loss value of 0, which means that an exit order fills each time the market price is not above one of the entry prices.

The script prompts the user to select three points before it starts its calculations. The first point specifies when order creation begins, the second determines when the single [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call occurs, and the third specifies when order creation stops:
