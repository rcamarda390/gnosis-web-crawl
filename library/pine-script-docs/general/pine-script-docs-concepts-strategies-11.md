---
title: "Strategies: Orders and trades"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Orders and trades."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-12.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Orders and trades.

## Orders and trades

Pine Script strategies use orders to initiate trades and manage positions, similar to real-world trading. In this context, an order is an instruction that a strategy sends to the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to perform a market action, and a trade is the resulting transaction that opens after the emulator fills an entry order. A market position is total of all open trades.

Let’s take a closer look at how strategy orders work and how they become trades. Every 20 bars, the following script creates a long [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) with [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) and draws a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label). It calls [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) on each bar from the global scope to generate a market order to close any open position:

```
//@version=6
strategy("Order execution demo", overlay = true, behind_chart = false)

//@variable Is `true` on every 20th bar, and `false` otherwise.
bool longCondition = bar_index % 20 == 0

// Place a long market order and draw a label when the `longCondition` value is `true`.
if longCondition
    strategy.entry("My Long Entry ID", direction = strategy.long)
    label.new(
        bar_index, high, text = "Long entry order created",
        color = color.lime, style = label.style_label_lower_right,
        textcolor = color.black, size = size.large
    )

// Place a market order to close any open position.
strategy.close_all()
```

Note that:
- Although the script calls [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) on every bar, the function creates a new exit order only if the strategy has an open position. If there is no open position, the function call has no effect.

## Orders and trades (cont. 1)

The blue arrows on the above chart show where the strategy entered a long position, and the purple arrows mark the bars where the strategy closed the position. Notice that the label drawings appear one bar before the entry markers, and the entry markers appear one bar before the closing markers. This sequence illustrates order creation and execution in action.

By default, the earliest point at which the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills an order is on the next available tick, because creating and filling an order on the same tick is unrealistic. If a strategy uses the default [calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), it updates its calculations only after a bar closes, meaning the next tick on which an order can fill is at the open of the following bar. For example, when the above script’s longCondition value is true on bar 20, the script places an entry order that fills on the next available tick, which is at the open of bar 21. When the script updates its calculations at the close of bar 21, it then places an exit order to close the current position on the following tick, at the open of bar 22.

## Order types

Pine Script strategies can simulate different order types to suit specific trading system needs. The main order types include [market](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [stop](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), and [stop-limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).
