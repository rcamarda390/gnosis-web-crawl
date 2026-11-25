---
title: "Declaration statements: ​dynamic_requests​ (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​dynamic_requests​ (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-29.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​dynamic_requests​ (cont. 3).

## ​dynamic_requests​ (cont. 3)

Note that:
- We included dynamic_requests = true in the [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) statement only to emphasize the dynamic_requests parameter. Specifying this argument is unnecessary; the value is true by default. A compilation error occurs if we change the value to false, because the library cannot export the custom function or call it within the example code’s [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure.
- The //@description [annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) at the top of the script sets a default description for the library. Similarly, the //@function, //@param, and //@returns annotations specify documentation for the exported function. Users who import this hypothetical library can hover over its identifiers to view the formatted text from these annotations. Additionally, the “Publish script” window uses these annotations to generate a default [publication description](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md).
- The source code includes //#region and //#endregion annotations to define collapsible regions that visually separate the library’s exported code from its non-exported code in the Pine Editor.

See the [Request](https://www.tradingview.com/script/Rpmobpw5-Request/) publication from the [TradingView](https://www.tradingview.com/u/TradingView/#published-scripts) account for an advanced example of a library that exports custom functions using dynamic requests.

[

Previous

#### Identifiers](/pine-script-docs/language/identifiers)[

Next

#### Variable declarations](/pine-script-docs/language/variable-declarations)

## On this page[

- Introduction](#introduction)[
- indicator()](#indicator)[
- title and shorttitle](#title-and-shorttitle)[
- overlay, scale, and behind_chart](#overlay-scale-and-behind_chart)[
- format and precision](#format-and-precision)[
- max_bars_back](#max_bars_back)[
- timeframe and timeframe_gaps](#timeframe-and-timeframe_gaps)[
- explicit_plot_zorder](#explicit_plot_zorder)[
- max_lines_count, max_labels_count, max_boxes_count, and max_polylines_count](#max_lines_count-max_labels_count-max_boxes_count-and-max_polylines_count)[
- calc_bars_count](#calc_bars_count)[
- dynamic_requests](#dynamic_requests)[
- strategy()](#strategy)[
- pyramiding](#pyramiding)[
- calc_on_every_tick, calc_on_order_fills, calc_on_every_history_tick, and process_orders_on_close](#calc_on_every_tick-calc_on_order_fills-calc_on_every_history_tick-and-process_orders_on_close)[
- slippage and backtest_fill_limits_assumption](#slippage-and-backtest_fill_limits_assumption)[
- default_qty_type and default_qty_value](#default_qty_type-and-default_qty_value)[
- initial_capital and currency](#initial_capital-and-currency)[
- commission_type and commission_value](#commission_type-and-commission_value)[
- close_entries_rule](#close_entries_rule)[
- margin_long and margin_short](#margin_long-and-margin_short)[
- risk_free_rate](#risk_free_rate)[
- use_bar_magnifier](#use_bar_magnifier)[
- fill_orders_on_standard_ohlc](#fill_orders_on_standard_ohlc)[
- library()](#library)[
- title](#title)[
- dynamic_requests](#dynamic_requests-1)
