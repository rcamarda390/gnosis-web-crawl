---
title: "Strategies: Slippage and unfilled limits (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Slippage and unfilled limits (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-56.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-58.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Slippage and unfilled limits (cont. 3).

## Slippage and unfilled limits (cont. 3)

The following example script places a limit order for 2% of the strategy’s equity at a bar’s [hlcc4](https://www.tradingview.com/pine-script-reference/v6/#var_hlcc4) price if the current [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) value is the highest price over a specified number of bars and no pending entry orders are active. The strategy closes the market position and cancels all pending orders if the current [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) value is the lowest price over the same length. Each time that the strategy triggers an order, it draws a horizontal line at the limitPrice value. It then updates the line on each bar until it closes the position or cancels the order:

```
//@version=6
strategy(
     "Verify price for limits example", overlay = true,
     default_qty_type = strategy.percent_of_equity, default_qty_value = 2
 )

int length = input.int(25, title = "Length")

//@variable Draws a line at the limit price of the most recent entry order.
var line limitLine = na

// Highest high and lowest low
highest = ta.highest(length)
lowest  = ta.lowest(length)

// Place an entry order and draw a new line when the the `high` equals the `highest` value and `limitLine` is `na`.
if high == highest and na(limitLine)
    float limitPrice = hlcc4
    strategy.entry("Long", strategy.long, limit = limitPrice)
    limitLine := line.new(bar_index, limitPrice, bar_index + 1, limitPrice)

// Close the open market position, cancel orders, and set `limitLine` to `na` when the `low` equals the `lowest` value.
if low == lowest
    strategy.cancel_all()
    limitLine := na
    strategy.close_all()

// Update the `x2` value of `limitLine` if it isn't `na`.
if not na(limitLine)
    limitLine.set_x2(bar_index + 1)

plot(highest, "Highest High", color = color.new(color.green, 50))
plot(lowest, "Lowest Low", color = color.new(color.red, 50))
```

## Slippage and unfilled limits (cont. 4)

By default, the broker emulator assumes that all limit orders are guaranteed to fill when the market price reaches their values. However, that may not be the case in a real-world market. Let’s add price verification to our script’s limit orders to account for potentially unfilled ones. In the example below, we added backtest_fill_limits_assumption = 3 to the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement. With this change, the broker emulator assumes that there is sufficient liquidity to fill a limit order only if the price moves three ticks beyond the order’s level. As shown below, using this fill assumption prevents the execution of some orders and changes the times of others:

NoticeUsing a nonzero backtest_fill_limits_assumption argument can affect the times at which limit orders execute, as shown above. However, regardless of the fill time, the broker emulator still executes verified limit orders at their specified prices. This behavior is a necessary compromise to preserve the intended fill prices of limit orders without causing lookahead bias, but it can also cause the orders to execute at times that may not be possible in real-word trading, especially if the argument is a large value. Therefore, we recommend that users exercise caution and understand this price-time limitation when applying price verification to limit orders.
