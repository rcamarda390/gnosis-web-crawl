---
title: "Release notes: July 2026"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: July 2026."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-6.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: July 2026.

## July 2026

#### Strategy improvements

We’ve added a parameter to the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement for defining a new calculation behavior: [calc_on_every_history_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). An argument for this parameter must include the parameter’s name (e.g., calc_on_every_history_tick = true). If the value is true, the script executes once for each available tick in every historical bar. As the script executes on a historical bar, the values of built-in price and volume variables, such as [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume), update on each tick to approximate the data that was available when the bar was still developing. This behavior allows for more granular calculations and order fills across a chart’s history, while also reducing the risk of lookahead bias in the simulation. This new feature is available on standard charts for users with Premium and Ultimate plans. See the [Altering calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more.

## July 2026 (cont. 1)

We’ve also made multiple changes to the “Settings/Properties” tab and the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) interface (formerly known as the Strategy Tester), including the following:
- The strategy report and the “Properties” tab now include a [Script execution](https://www.tradingview.com/support/solutions/43000786178/) menu, where users can customize the strategy’s allowed executions. The [calc_on_every_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [calc_on_every_history_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), and [calc_on_order_fills](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) parameters of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement define the default settings enabled in this menu.
- The former “Using bar magnifier” checkbox has been changed to a new [Bar detalization](https://www.tradingview.com/support/solutions/43000786180/) menu, which is available in the “Properties” tab and at the top of the strategy report. This menu replaces the Bar Magnifier feature; it controls the level of intrabar detail available for filling orders and updating calculations on historical bars. The use_bar_magnifier parameter defines the strategy’s default “Bar detalization” setting. See the [Adjusting historical bar detail](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more.
- The former “Fill orders using standard OHLC” checkbox for specifying whether a strategy uses real prices on [Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436/) charts has been replaced by a “Heikin Ashi mode” dropdown input. The input appears in the “Properties” tab only while the strategy runs on a Heikin Ashi chart. The fill_orders_on_standard_ohlc parameter defines the default state of this input.
