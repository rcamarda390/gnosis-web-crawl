---
title: "Strategies: ​strategy.exit()​ (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.exit()​ (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-24.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.exit()​ (cont. 6).

## ​strategy.exit()​ (cont. 6)

```
//@version=6
strategy("Multi-level exit demo", "test", overlay = true, behind_chart = false)

//@variable Is `true` on every 100th bar, and `false` otherwise.
bool buyCondition = bar_index % 100 == 0

//@variable The take-profit price for "exit1" orders.
var float takeProfit1 = na
//@variable The take-profit price for "exit2" orders.
var float takeProfit2 = na
//@variable The stop-loss price for "exit1" orders.
var float stopLoss1 = na
//@variable The stop-loss price for "exit2" orders.
var float stopLoss2 = na

if buyCondition
    // Update the `takeProfit*` and `stopLoss*` values.
    if strategy.opentrades == 0
        takeProfit1 := close * 1.01
        takeProfit2 := close * 1.02
        stopLoss1   := close * 0.99
        stopLoss2   := close * 0.98
    // Place a long market order with a `qty` value of 2.
    strategy.entry("buy", strategy.long, qty = 2)
    // Place an "exit1" bracket with a `qty` value of 1 at the `takeProfit1` and `stopLoss1` levels.
    strategy.exit("exit1", "buy", limit = takeProfit1, stop = stopLoss1, qty = 1)
    // Place an "exit2" bracket with a `qty` value of 3 at the `takeProfit2` and `stopLoss2` levels.
    // The size of the resulting orders *decreases* to match the open position,
    // because the "exit1" bracket always fills first.
    strategy.exit("exit2", "buy", limit = takeProfit2, stop = stopLoss2, qty = 3)

// Set the `takeProfit1` and `stopLoss1` values to `na` when the price reaches either value.
if high >= takeProfit1 or low <= stopLoss1
    takeProfit1 := na
    stopLoss1   := na
// Set the `takeProfit2` and `stopLoss2` values to `na` when the price reaches either value.
if high >= takeProfit2 or low <= stopLoss2
    takeProfit2 := na
    stopLoss2   := na

// Plot the `takeProfit*` and `stopLoss*` series to visualize the levels.
plot(takeProfit1, "TP1", color.green, style = plot.style_circles)
plot(takeProfit2, "TP2", color.green, style = plot.style_circles)
plot(stopLoss1,   "SL1", color.red,   style = plot.style_circles)
plot(stopLoss2,   "SL2", color.red,   style = plot.style_circles)
```

## ​strategy.exit()​ (cont. 7)

As we can see from the trade markers on the chart above, the strategy first executes the “exit1” take-profit or stop-loss order to reduce the open position by one share, leaving only one remaining share in the position. However, the “exit2” order bracket has a specified size of three shares, which exceeds the remaining position. Rather than using this specified quantity, the strategy automatically reduces the “exit2” orders to one share, allowing it to close the position successfully.

Note that:
- The broker emulator fills only one exit order from the “exit1” bracket, not both. If a [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call generates more than one exit order type for an entry ID, the strategy fills the only the first triggered one and automatically cancels the others.
- The strategy reduces the “exit2” orders because all orders from the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) calls automatically belong to the same [strategy.oca.reduce](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.oca.reduce) OCA group by default. See the [OCA groups](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section below to learn more.

When creating multiple exit orders with different [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) calls, it’s crucial to note that the orders from each call automatically reserve a portion of the open position. The orders from one [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call cannot exit the portion of a position that a previous call already reserved.
