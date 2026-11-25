---
title: "Strategies: ​process_orders_on_close​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​process_orders_on_close​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-51.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-53.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​process_orders_on_close​.

## ​process_orders_on_close​

The process_orders_on_close parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specifies the default behavior of orders created on a bar’s closing tick. If the value is true, the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) can fill orders created on a bar’s close immediately, on the same tick, rather than waiting for the next available tick. If the value is false (the default), the earliest point at which the emulator can fill orders created on a bar’s closing tick is on the next tick, at the open of the following bar. Script users can override the specified default behavior via the “Order execution delay” dropdown menu in the “Settings/Properties” tab.

Strategies apply a one-tick delay to order fills by default because creating and filling an order on the same tick is typically unrealistic in real-world trading. However, simulating order fills at a bar’s close can be useful in some scenarios, such as when backtesting manual strategies in which traders exit a position immediately before the market closes, or when using [order fill alerts](https://www.tradingview.com/pine-script-docs/concepts/concepts/alerts/#order-fill-events) to potentially trigger real-world orders before the start of the next trading session.

Note

Sending alerts to a third-party service for filling orders when using this setting might not work as a trader intends, especially in non-continuous markets, because the alerts still occur after the session closes. Depending on the external service and the type of market, real-world orders based on such alerts might not fill until after the market opens again.

This setting does not affect the execution of orders that a strategy places before a bar’s closing tick. If a strategy places orders on the ticks within a bar, the broker emulator fills those orders on the next available tick.

## ​process_orders_on_close​ (cont. 1)

The following example demonstrates how removing the execution delay in orders at a bar’s close changes the timing of trades. The initial script below uses the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command to place alternating long and short [market orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) across the dataset. The script places an order only at the close of each bar, then highlights the chart’s background in blue or red to indicate the order direction. The [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement does not include a process_orders_on_close argument. Therefore, the broker emulator applies a one-tick delay to all orders placed on a bar’s close by default. As shown by the trade markers on the chart’s bars, after the strategy creates an order, the broker emulator fills the order at the open of the following bar:

```
//@version=6
strategy("Default delay demo", overlay = true)

//@variable A translucent blue or red on each bar where a `strategy.entry()` call executes.
color entryColor = na

if bar_index % 10 == 0
    // Place a long entry order and assign a blue color to `entryColor` if a short position or no position is open.
    if strategy.position_size <= 0
        strategy.entry("Buy", strategy.long)
        entryColor := color.new(color.blue, 80)
    // Otherwise, place a short entry order and assign a red color to `entryColor`.
    else
        strategy.entry("Sell", strategy.short)
        entryColor := color.new(color.red, 80)

// Highlight the chart's background to indicate when the entry orders occur.
bgcolor(entryColor, title = "Entry order highlight")
```
