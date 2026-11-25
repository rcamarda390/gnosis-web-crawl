---
title: "Declaration statements: ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_o"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_o."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-18.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_o.

## ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_on_close​ (cont. 1)

The calc_on_order_fills parameter specifies whether the strategy can immediately recalculate and place additional orders on any bar where an order fills by default. If the value is true, the strategy re-executes on the next available tick following any tick where the broker emulator fills an order, even if that tick occurs during an open bar. This behavior enables the script to execute more than once on any bar where an order fill occurs – up to four times per historical bar by default (at the open, high, low, and close), and up to once for each new tick on a realtime bar. As the script executes on historical ticks, the variables that store price and volume information for the current bar consistently store the bar’s final values. This behavior can cause lookahead bias when executing on ticks before a bar’s close. See the [calc_on_order_fills](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more.

## ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_on_close​ (cont. 2)

The calc_on_every_history_tick parameter specifies whether the strategy executes on every available tick on historical bars by default. An argument for this parameter must include the parameter’s name (e.g., calc_on_every_history_tick = true). If the value is true, the strategy executes on all historical ticks, even the ticks where the broker emulator does not fill a new order. As the script executes across the historical data, the values of the built-in variables that hold price and volume information for the current bar update on each tick to represent the bar’s developing values rather than its final values. With this setting, the script executes four times per historical bar, or up to four times per lower-timeframe bar if the script uses high [historical bar detail](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). This strategy behavior is available only to accounts with Premium and Ultimate [plans](https://www.tradingview.com/pricing/), and it is usable only on standard chart types.

NoticeModifying a strategy’s execution settings can cause it to behave differently on realtime bars and historical bars, and therefore [repaint](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) after it reloads. Additionally, with recalculation after order fills enabled, the broker emulator can fill some historical orders at prices that are not typically possible in real-world trading. Therefore, when modifying these settings, exercise caution and examine the script’s behaviors carefully to avoid misleading results.

## ​calc_on_every_tick​, ​calc_on_order_fills​, ​calc_on_every_history_tick​, and ​process_orders_on_close​ (cont. 3)

The process_orders_on_close parameter specifies whether the broker emulator can fill an order on the same closing tick where the strategy creates the order by default. If the value is false (default), the earliest point at which the broker emulator can fill an order that occurs on a bar’s close is at the open of the following bar, because that point is the next possible tick. If the value is true, the emulator fills the order immediately on the bar’s close instead of waiting for the next bar’s opening tick.

For example, the following strategy simulates opening a position after one exponential moving average (EMA) crosses over another. On each bar where the EMAs cross, the script highlights the chart’s background, then creates a long or short [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) on that bar’s closing tick. With the default behavior defined by process_orders_on_close = false, the broker emulator does not fill each order on the same bar where the strategy creates it. Instead, it fills the order at the open of the following bar, because that point is the next available tick:
