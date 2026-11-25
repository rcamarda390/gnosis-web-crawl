---
title: "Strategies: ​calc_on_every_tick​ (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​calc_on_every_tick​ (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-45.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-47.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​calc_on_every_tick​ (cont. 3).

## ​calc_on_every_tick​ (cont. 3)

Because this strategy allows executions on every realtime tick, it updates its calculations and can place new orders after each new update from the data feed. Below, we applied the script to a chart and let it run on several realtime bars. On the chart’s historical bars, the script places up to one market order per bar, and the broker emulator fills each order at the open of the following bar. By contrast, on realtime bars (the bars with an orange background), the script places multiple orders per bar – one for every tick on which the latest available [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value equals the highest or lowest value over the specified length. Additionally, the broker emulator fills most of the orders on each highlighted bar before the next bar opens, because every update to a realtime bar is a valid tick for filling orders:

After we refresh our chart and run the script on the same bars again, the elapsed realtime bars from the previous script run become historical bars in the new run, and the script’s behavior changes on those bars. Rather than placing multiple orders per bar on the former realtime bars, the script places only one order on each closed bar whose final price equals the highest or lowest value, and the broker emulator fills that order at the open of the following bar:

Note that:
- This strategy also behaves differently if we enable executions after each order fill or on each historical tick, because both settings allow additional executions and fill prices for orders on historical bars. See the [calc_on_order_fills](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) and [calc_on_every_history_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) sections below to learn more.

## ​calc_on_every_tick​ (cont. 4)

TipWhen using the “On realtime bar tick” setting, users can help align script behaviors on historical and realtime bars by enabling the “On history bar tick” setting. When active, the script executes on each available tick across historical bars to approximate how the strategy would behave when executing on those bars as they formed. Allowing executions on historical ticks does not eliminate repainting. However, it can help reduce significant differences between the script’s behaviors on historical and realtime bars for more realistic results. See the [calc_on_every_history_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section for more information.

## ​calc_on_order_fills​

The calc_on_order_fills parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement affects the default behavior of the strategy’s executions on both historical bars and realtime bars. If the value is true, the script performs an additional execution on each tick where the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills an order. The default value is false. Script users can override the specified default behavior by selecting the “On order fill” checkbox from the [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings in the “Settings/Properties” tab and at the top of the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

When using this setting, a strategy updates its calculations and can place new orders immediately after an order fills, without waiting for a bar’s closing tick. Those extra calculations update the strategy.* built-ins with more granular information that is otherwise not available until the closing tick, such as the current size or the average price of a new or modified position. This behavior is sometimes useful when backtesting or forward testing strategies that enter and exit trades mid-bar.
