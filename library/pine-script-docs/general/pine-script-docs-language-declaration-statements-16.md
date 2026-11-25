---
title: "Declaration statements: ​pyramiding​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​pyramiding​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-17.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​pyramiding​ (cont. 1).

## ​pyramiding​ (cont. 1)

As shown below, although the strategy’s long condition (highlighted by the purple background) occurs five times before the short condition (highlighted by the orange background), the strategy executes only three entry orders for each long position instead of five. Once the number of open trades reaches three, it does not execute new long entry orders until after the short order closes the existing long position:

```
//@version=6
strategy("Strategy `pyramiding` demo", overlay = true, pyramiding = 3, default_qty_value = 10)

// The `pyramiding = 3` argument above specifies that, by default, the strategy cannot use `strategy.entry()` calls to
// maintain an open position consisting of more than three trades.

//@variable The value for the short condition: `true` on every 30th bar, and `false` otherwise.
bool sellCondition = bar_index % 30 == 0
//@variable The value for the long condition: `true` on every 5th bar, excluding multiples of 30, and `false` otherwise.
bool buyCondition = bar_index % 5 == 0 and not sellCondition

if buyCondition
    // Place a market order named "buy" to close any short position and enter or add to a long position.
    strategy.entry("buy", strategy.long)
if sellCondition
    // Place a market order named "sell" to close any long position and enter or add to a short position.
    strategy.entry("sell", strategy.short)

// Highlight the background when the `buyCondition` or `sellCondition` value is `true`.
bgcolor(
    sellCondition ? color.new(color.orange, 80) : buyCondition ? color.new(color.purple, 85) : na,
    title = "Order conditions highlight"
)
```

## ​pyramiding​ (cont. 2)

Note that:
- By default, the orders from the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command automatically close an existing position in the opposite direction and enter a new trade with the specified quantity. See the [Reversing positions](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page for more information about this behavior.
- The default_qty_value argument in the declaration statement specifies the initial default size of the strategy’s orders. See the [default_qty_type and default_qty_value](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) section to learn more.
- The strategy enters a new trade after every occurrence of the long condition only if the pyramiding value is at least 5.

## ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_on_close​

The calc_on_every_tick, calc_on_order_fills, calc_on_every_history_tick, and process_orders_on_close parameters of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specify the strategy’s default [calculation behaviors](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). If the argument for each of these parameters is false (default), the strategy executes strictly once per bar, on each bar’s closing tick, and the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills each order from the strategy on the open of the next available bar. Specifying a value of true for any of these parameters changes the strategy’s default execution and order-fill behaviors. Script users can override the specified defaults by adjusting the [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings and the “Order execution delay” input in the script’s “Settings/Properties” tab.

The calc_on_every_tick parameter specifies whether the strategy performs a new execution on each new tick of a [realtime bar](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) by default. If the value is true, the strategy executes once after every update from the realtime data feed, similar to how an indicator executes, instead of waiting for each realtime bar to close. This parameter does not affect the strategy’s executions on historical bars, because realtime tick information is not available on those bars.
