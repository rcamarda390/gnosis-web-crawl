---
title: "Strategies: ​strategy.entry()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.entry()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-17.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.entry()​.

## ​strategy.entry()​

The [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command generates entry orders. Its unique features help simplify opening and managing positions. This order placement command generates [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) by default. It can also create [limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [stop](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), and [stop-limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) orders by using the limit and stop parameters, as explained in the [Order types](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section above.

#### Reversing positions

One of the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command’s unique features is its ability to reverse an open position automatically. By default, when an order from a [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) call executes while a position is open in the opposite direction, the command automatically adds the position’s size to the new order’s size. The added quantity allows the order to close the current position and open a new position for the specified number of contracts/lots/shares/units in the new direction.

For instance, if a strategy has an open position of 15 shares in the [strategy.long](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.long) direction, then calls [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) to place a new [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) in the [strategy.short](https://www.tradingview.com/pine-script-reference/v6/#const_strategy.short) direction, the size of the resulting transaction is the specified entry size plus 15 shares.

## ​strategy.entry()​ (cont. 1)

The example below demonstrates this behavior in action. On each 100th bar, the script calls [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) with the argument qty = 15 to enter a long position of 15 shares. Then, 50 bars later, it executes another call with a qty argument of 5, to enter a short position of five shares. The script also highlights the chart’s background in blue when the long condition occurs, and in red when the short condition occurs, to indicate the bars where it places each order:

```
//@version=6
strategy("Reversing positions demo", overlay = true)

//@variable Is `true` on every 100th bar, and `false` otherwise.
bool buyCondition = bar_index % 100 == 0
//@variable Is `true` on every 50th bar, and `false` otherwise.
bool sellCondition = bar_index % 50 == 0

if buyCondition
    // Place a "buy" market order to close any short position and enter a long position of 15 shares.
    strategy.entry("buy", strategy.long, qty = 15)
else if sellCondition
    // Place a "sell" market order to close any long position and enter a short position of 5 shares.
    strategy.entry("sell", strategy.short, qty = 5)

// Highlight the background when the `buyCondition` or `sellCondition` value is `true`.
bgcolor(buyCondition  ? color.new(color.blue, 90) : sellCondition ? color.new(color.red, 90) : na)
```
