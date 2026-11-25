---
title: "Strategies: ​strategy.exit()​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.exit()​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-22.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.exit()​ (cont. 2).

## ​strategy.exit()​ (cont. 2)

The following example creates exit bracket (take-profit and stop-loss) orders with the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command. When the buyCondition value is true, the script calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to place a “buy” [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). Then, it calls the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command with limit and stop arguments to create a take-profit order at the limitPrice value and a stop-loss order at the stopPrice value. The script plots the limitPrice and stopPrice values on the chart to visualize the exit order prices:

```
//@version=6
strategy("Take-profit and stop-loss demo", overlay = true)

//@variable Is `true` on every 100th bar, and `false` otherwise.
bool buyCondition = bar_index % 100 == 0

//@variable Stores the current take-profit order price.
var float takeProfit = na
//@variable Stores the current stop-loss order price.
var float stopLoss = na

if buyCondition
    // Update the `takeProfit` and `stopLoss` values.
    if strategy.opentrades == 0
        takeProfit := close * 1.01
        stopLoss   := close * 0.99
    // Place a long market order.
    strategy.entry("buy", strategy.long)
    // Place a take-profit order at the `takeProfit` value and a stop-loss order at the `stopLoss` value.
    strategy.exit("exit", "buy", limit = takeProfit, stop = stopLoss)

// Set the `takeProfit` and `stopLoss` values to `na` when the position closes.
if ta.change(strategy.closedtrades) > 0
    takeProfit := na
    stopLoss   := na

// Plot the `takeProfit` and `stopLoss` series to visualize the exit levels.
plot(takeProfit, "TP", color.green, style = plot.style_circles)
plot(stopLoss,   "SL", color.red,   style = plot.style_circles)
```

## ​strategy.exit()​ (cont. 3)

Note that:
- We did not specify a qty or qty_percent argument in the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call, meaning it creates orders to exit 100% of the “buy” order’s size.
- The [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command’s exit orders do not necessarily execute at the specified prices. Strategies can fill [limit orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) at better prices and [stop orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) at worse prices, depending on the range of values available to the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

If a [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call includes a from_entry argument, the resulting exit orders apply to only the existing entry orders that have a matching ID. If the specified from_entry value does not match the entry ID of any trade in the current position, the command does not create any exit orders.

Below, we changed the from_entry argument of the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call in our previous script to "buy2", instructing the command to create exit orders only for open trades that have the “buy2” entry ID. This version does not place any exit orders, because the strategy does not create any entry order with the “buy2” ID:
