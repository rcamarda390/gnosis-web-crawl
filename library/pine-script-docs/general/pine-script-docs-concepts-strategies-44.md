---
title: "Strategies: Altering calculation behavior (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Altering calculation behavior (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-43.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-45.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Altering calculation behavior (cont. 1).

## Altering calculation behavior (cont. 1)

Users can configure a strategy to perform more than one execution per historical or realtime bar, allowing for more granular calculations and order fills, by selecting the checkboxes in the strategy’s [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings. Users can also change the strategy’s order delay on closed bars to zero ticks by selecting the “None” option from the “Order execution delay” input in the “Settings/Properties” tab. Programmers can set the default script execution and order delay behaviors by including arguments for the calc_on_every_tick, calc_on_order_fills, calc_on_every_history_tick, and process_orders_on_close parameters in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.

The sections below explain how each of these parameters affects a strategy’s default calculation behaviors.

NoticeModifying a strategy’s “Script execution” settings can cause [repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) in the strategy’s calculations and results, because they define different behaviors for historical and realtime bars, and both types of bars often have different levels of intrabar detail. Such differences can affect the behavior of [order placement commands](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), and any variables or fields that use the [varip declaration mode](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md). Therefore, when modifying these settings, we recommend inspecting a strategy’s logic carefully to ensure that it behaves as intended.

## ​calc_on_every_tick​

The calc_on_every_tick parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specifies the default behavior of the strategy’s executions on realtime bars. If the value is true, the script executes to update its calculations on every new tick in an open realtime bar, similar to an indicator. The default value is false. Script users can override the specified default by selecting the “On realtime bar tick” checkbox from the [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings in the “Settings/Properties” tab and at the top of the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

Configuring a strategy to execute on each realtime tick is sometimes useful when forward testing or updating visuals on live data, because it allows the strategy to perform more granular calculations using the latest price and volume updates for an open bar. However, depending on the strategy’s logic, using this setting can also cause the strategy to behave differently across historical and realtime bars, leading to [repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) in the strategy’s orders and performance results. After a script reloads, all elapsed realtime bars from the previous run become historical bars in the new run, and the new historical bars do not preserve intrabar data from previous realtime ticks. Consequently, if a strategy places orders on the ticks within an open bar, it might not be able to reproduce the same orders after reloading.
