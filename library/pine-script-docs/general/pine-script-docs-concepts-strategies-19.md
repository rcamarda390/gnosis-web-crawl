---
title: "Strategies: ​strategy.order()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.order()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-20.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.order()​.

## ​strategy.order()​

The [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) command generates a basic order. Unlike other order placement commands, which can behave differently based on a strategy’s properties and open trades, this command ignores most properties, such as [pyramiding](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), and simply creates orders with the specified parameters. This command generates [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) by default. It can also create [limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [stop](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), and [stop-limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) orders by using the limit and stop parameters. Orders from [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) calls can open new positions and modify or close existing ones. When a strategy executes an order from this command, the resulting market position is the net sum of the open position size and the filled order quantity.

The following script uses [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) calls to enter and exit positions. The strategy places a long [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) for 15 units once every 100 bars. On every 25th bar that is not a multiple of 100, it places a short market order for five units. The script also highlights the background to signify where the strategy places each “buy” and “sell” order:

## ​strategy.order()​ (cont. 1)

```
//@version=6
strategy("`strategy.order()` demo", overlay = true)

//@variable Is `true` on every 100th bar, and `false` otherwise.
bool buyCondition = bar_index % 100 == 0
//@variable Is `true` on every 25th bar, and `false` otherwise.
bool sellCondition = bar_index % 25 == 0

if buyCondition
    // Place a "buy" market order to trade 15 units in the long direction.
    strategy.order("buy", strategy.long, qty = 15)
else if sellCondition
    // Place a "sell" market order to trade 5 units in the short direction.
    strategy.order("sell", strategy.short, qty = 5)

// Highlight the background when the `buyCondition` or `sellCondition` value is `true`.
bgcolor(buyCondition ? color.new(color.blue, 90) : sellCondition ? color.new(color.red, 90) : na)
```

The strategy above never opens a short position. Unlike the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command, the [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) command does not automatically [reverse](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) open positions. After filling a “buy” order, the strategy has an open long position of 15 units. The three subsequent “sell” orders reduce the position by five units each, and 15 - 5 * 3 = 0. In other words, the strategy opens a long position on every 100th bar and gradually reduces the size to 0 using three successive short orders. If we used the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command instead of [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) in this example, the strategy would alternate between entering long and short trades of 15 and five units, respectively.
