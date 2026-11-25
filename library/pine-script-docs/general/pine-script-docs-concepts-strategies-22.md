---
title: "Strategies: ​strategy.exit()​ (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.exit()​ (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-23.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.exit()​ (cont. 4).

## ​strategy.exit()​ (cont. 4)

```
//@version=6
strategy("Invalid `from_entry` ID demo", overlay = true)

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
    // Attempt to place an exit bracket for "buy2" entries.
    // This call has no effect because the strategy does not create entry orders with the "buy2" ID.
    strategy.exit("exit", "buy2", limit = takeProfit, stop = stopLoss)

// Set the `takeProfit` and `stopLoss` values to `na` when the position closes.
if ta.change(strategy.closedtrades) > 0
    takeProfit := na
    stopLoss   := na

// Plot the `takeProfit` and `stopLoss` series to visualize the exit levels.
plot(takeProfit, "TP", color.green, style = plot.style_circles)
plot(stopLoss,   "SL", color.red,   style = plot.style_circles)
```

Note that:
- If a [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call does not include a from_entry argument, it creates exit orders for all open trades in the current position, regardless of their entry IDs. See the [Exits for multiple entries](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section below to learn more.

#### Partial and multi-level exits

## ​strategy.exit()​ (cont. 5)

Strategies can use more than one call to the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command to create successive partial exit orders for the same entry ID. This behavior helps simplify the formation of multi-level exit strategies. To exit from a position using multiple [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) calls, include a qty or qty_percent argument in each call to specify the portion of the traded quantity to close. If the sum of the exit order sizes exceeds the open position, the strategy automatically reduces their sizes to match the total size of the position.

NoteIf a [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call includes both qty and qty_percent arguments, the command uses the qty value to size the order and ignores the qty_percent value.

The following example demonstrates a simple strategy that creates two partial exit order brackets for an entry ID. When the buyCondition value is true, the script places a “buy” [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) for two shares with a [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) call, and it creates “exit1” and “exit2” bracket orders using two calls to [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit). The first call uses a qty value of 1, and the second uses a qty value of 3:
