---
title: "Strategies: ​calc_on_every_tick​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​calc_on_every_tick​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-44.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-46.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​calc_on_every_tick​ (cont. 1).

## ​calc_on_every_tick​ (cont. 1)

The following example demonstrates how executing a strategy’s logic on each new tick can significantly change the behavior of orders on realtime bars. If the current value of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable is the highest value in the series over a specified length, the script below calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to place a long entry order. Otherwise, if the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value is the lowest over the same length, the script uses a separate [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) call to place a short entry order. We included calc_on_every_tick = true in the script’s [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement to allow a new execution on each realtime tick by default:

## ​calc_on_every_tick​ (cont. 2)

```
//@version=6
strategy(
    "Executions on realtime ticks demo", overlay = true, behind_chart = false,
    pyramiding = 20, calc_on_every_tick = true
)

//@variable The number of bars in the highest and lowest calculations.
int lengthInput = input.int(15, "Length", minval = 1)

// Calculate the highest and lowest `close` values over the input length.
float highest = ta.highest(close, lengthInput)
float lowest  = ta.lowest(close, lengthInput)

// Place a long market order if the `close` value equals the `highest` value.
if close == highest
    strategy.entry("Buy", strategy.long)
// Otherwise, place a short market order if the `close` value equals the `lowest` value.
if close == lowest
    strategy.entry("Sell", strategy.short)

// Highlight the background of realtime bars.
bgcolor(barstate.isrealtime ? color.new(color.orange, 80) : na, title = "Realtime bar highlight")

// Plot the `highest` and `lowest` series.
plot(highest, "Highest close", color = color.lime)
plot(lowest,  "Lowest close",  color = color.red)
```

Note that:
- The script uses a [pyramiding](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) value of 20, which allows to 20 entries per position using calls to the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command.
- The script indicates realtime bars by highlighting the chart’s background in orange when the [barstate.isrealtime](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isrealtime) value is true.
