---
title: "Execution model: Executions on historical bars (cont. 11)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on historical bars (cont. 11)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-14.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on historical bars (cont. 11).

## Executions on historical bars (cont. 11)

If we include calc_on_order_fills = true in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, then by default, the runtime system re-executes the script on a bar after each new order fill to update the calculations. Our script’s logic generates a new order on every execution, and the broker emulator considers historical bars to have four ticks for filling orders by default (the open, high, low, and close). Therefore, with this change, the script executes four times per historical bar instead of only once. As shown below, the strategy now shows four trade markers on each historical bar, and the executionNum value is four times that of the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) variable:

```
//@version=6
strategy("Calculation after order fill on historical bars demo", calc_on_order_fills = true)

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

## Executions on historical bars (cont. 12)

Note that:
- This script can execute more than four times per chart bar if it enables high [historical bar detail](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). When using high historical detail, the broker emulator uses OHLC values from a lower timeframe to determine the available historical ticks for filling orders. Therefore, the script executes up to four times per lower-timeframe bar when using this setting.
- The script can execute numerous times on a realtime bar, depending on the updates from the data feed, because each new update to the bar is a valid tick for filling the strategy’s orders.
- An alternative way to confirm the script’s increased execution count is to select and clear the “On order fill” check box in the strategy’s [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings while [profiling](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) the code.
