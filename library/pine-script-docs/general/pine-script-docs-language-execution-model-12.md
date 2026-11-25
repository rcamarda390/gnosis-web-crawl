---
title: "Execution model: Executions on historical bars (cont. 9)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on historical bars (cont. 9)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-13.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on historical bars (cont. 9).

## Executions on historical bars (cont. 9)

It’s important to note that, unlike indicators, [strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) can execute more than once per historical bar, depending on the specified [calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). If the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement includes calc_on_order_fills = true, or if the user selects the “On order fill” checkbox in the strategy’s [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings, the runtime system executes the script on each available tick where the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills an order, or once per bar when there is no order to fill. Similarly, if the statement includes calc_on_every_history_tick = true, or if the user selects the “On history bar tick” checkbox in the strategy’s execution settings, the system executes the script on every historical tick – even on the ticks where the broker emulator does not fill an order.

Let’s look at a simple example. The following strategy changes the direction of its simulated position on each execution. If there is an open short position or no position, the strategy places a [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to close all short trades and enter a long trade. If a long position is open, the strategy places a market order to close it and open a short trade.

As with the previous example, this script increments an executionNum variable declared with [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) to count new executions, plots the result alongside the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) series for comparison, and highlights the background of historical bars in orange with a [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) call:

## Executions on historical bars (cont. 10)

```
//@version=6
strategy("Default strategy behavior on historical bars demo")

// Place a market order to close short trades and enter a long trade when there is a short position or no position.
// Otherwise, if a long position is open, place a market order to close the long trades and enter a short trade.
if strategy.position_size <= 0
    strategy.entry("Long", strategy.long)
else
    strategy.entry("Short", strategy.short)

//@variable Tracks the current execution number, where 0 represents the first execution.
varip int executionNum = -1
// Add 1 to the `executionNum` value.
executionNum += 1

// Display the `executionNum` and `bar_index` series in a separate pane.
plot(executionNum, "Execution number", color.purple, 5)
plot(bar_index,    "Bar index",        color.aqua,   2)

// Highlight the chart's background in translucent orange when `barstate.ishistory` is `true`.
bgcolor(barstate.ishistory ? color.new(color.orange, 70) : na, title = "Historical highlight", force_overlay = true)
```

Note that:
- The [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command creates entry orders. By default, a long entry using this command reverses an open short position, and a short entry reverses an open long position. See the [Reversing positions](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more.

The script above uses the default calculation behavior: it places a new order only at the close of each bar. The broker emulator fills the order at the next bar’s opening price, as the trade markers on the chart above indicate. The executionNum and [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) plots show the same values because the script executes only once per bar.
