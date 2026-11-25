---
title: "Strategies: Commission (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Commission (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-54.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-56.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Commission (cont. 3).

## Commission (cont. 3)

```
//@version=6
// This declaration statement's `default_qty_*` arguments specify that `strategy.entry()` calls create orders
// with 2% of the available equity by default.
// The `commission_*` arguments specify that the strategy simulates a commission of 1% of each transaction's value.
strategy(
    "Commission demo", overlay = true, default_qty_value = 2, default_qty_type = strategy.percent_of_equity,
    commission_type = strategy.commission.percent, commission_value = 1
)

//@variable The number of bars for the `ta.highest()` and `ta.lowest()` calculations.
lengthInput = input.int(10, "Length", minval = 1)

// Determine the highest and lowest `close` values over `lengthInput` bars.
float highest = ta.highest(close, lengthInput)
float lowest  = ta.lowest(close, lengthInput)

switch close
    // Place a long market order if the current `close` value is equal to the `highest` value.
    highest => strategy.entry("Long", strategy.long)
    // Place an order to close the position if the `close` value is equal to the `lowest` value.
    lowest  => strategy.close("Long")

// Plot the calculated `highest` and `lowest` series across the bars for reference.
plot(highest, "Highest close", color.new(color.lime, 50), 2)
plot(lowest,  "Lowest close",  color.new(color.red, 50),  2)
```

## Slippage and unfilled limits

In real-world trading, orders may execute at prices that differ from what the trader intended, due to volatility, liquidity, order size, and other market factors. Such differences can profoundly impact a strategy’s performance. The disparity between the expected fill price of an order and the actual fill price is known as slippage. Slippage is dynamic and unpredictable, making it impossible to simulate precisely. However, applying a small, fixed amount of slippage to every order in a backtest or forward test can help overall performance results align more closely with reality. Programmers can specify a strategy’s default slippage amount, as a fixed number of ticks, by including a slippage argument in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. The default argument is 0. Script users can override the specified default by adjusting the “Slippage” input in the strategy’s “Settings/Properties” tab.

The following example demonstrates how simulating slippage impacts the fill prices of [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) in a strategy test. The script below places a “Buy” market order of 2% equity when the market price is above a rising EMA, then closes the position with another market order when the price dips below the EMA while it’s falling. The [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement includes the argument slippage = 20. Therefore, by default, each order fills 20 ticks beyond the intended price in the unfavorable direction (higher for long orders, and lower for short orders). The script plots the each order’s expected fill price along with the simulated fill price after slippage to visually compare the difference:
