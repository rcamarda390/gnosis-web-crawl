---
title: "Strategies: ​calc_on_order_fills​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​calc_on_order_fills​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-46.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-48.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​calc_on_order_fills​ (cont. 1).

## ​calc_on_order_fills​ (cont. 1)

The example script below uses the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to place a “Buy” entry order on any bar where the value of the [strategy.position_size](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_size) variable is 0. It also calls the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command on each bar to place “Exit” bracket orders to close any active “Buy” trade. The script calculates the stop-loss and take-profit prices for the exit orders based on the value of the [strategy.position_avg_price](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_avg_price) variable.

The [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement includes the argument calc_on_order_fills = true. Therefore, in addition to updating calculations on each bar’s close, the strategy performs new calculations on each tick where the broker emulator fills a “Buy” or “Exit” order by default. Each time an “Exit” order fills, the strategy’s position size reverts to 0, triggering a new “Buy” order. The emulator then fills the “Buy” order on the next available tick, and the [strategy.position_avg_price](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_avg_price) value automatically updates on that tick to store the average price of the new position. The strategy then uses the updated price to set the prices of new “Exit” orders. This cycle of intrabar entries and exits repeats across the bars in the dataset:

## ​calc_on_order_fills​ (cont. 2)

```
//@version=6
strategy("Executions after order fills demo", overlay = true, calc_on_order_fills = true)

float stopSize   = input.float(5.0, "SL %", minval = 0.0) / 100.0
float profitSize = input.float(5.0, "TP %", minval = 0.0) / 100.0

// The condition that triggers the entry order is `true` after each tick where an "Exit"
// order fills.
if strategy.position_size == 0.0
    strategy.entry("Buy", strategy.long)

// After each order fill, the values of these variables update immediately rather
// than only at the bar's closing tick.
float stopLoss   = strategy.position_avg_price * (1.0 - stopSize)
float takeProfit = strategy.position_avg_price * (1.0 + profitSize)

strategy.exit("Exit", stop = stopLoss, limit = takeProfit)
```

Note that:
- This strategy can [repaint](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) after running on realtime bars. As the strategy runs on historical bars, the broker emulator uses the chart’s OHLC prices or the prices from a lower timeframe to determine the ticks available for filling orders, depending on the selected level of [historical bar detail](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). By contrast, each new update to a realtime bar is a valid tick on which an order can fill. Consequently, when elapsed realtime bars become historical bars after the script reloads, the strategy may place or fill orders on those bars at different prices or times.
- If we deactivate executions after order fills, the strategy would not place new orders before a bar closes. Instead, it would wait for a bar’s closing tick before placing any “Buy” order. The broker emulator would then fill the order at the open of the following bar, and the [strategy.position_avg_price](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_avg_price) variable would return a usable value for calculating the “Exit” order prices on that bar.
