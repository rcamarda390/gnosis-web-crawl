---
title: "Execution model: Executions on historical bars (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Executions on historical bars (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-9.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Executions on historical bars (cont. 1).

## Executions on historical bars (cont. 1)

While the script loads, the runtime system performs the following steps for each bar that it accesses:
1. It updates the built-in variables that hold bar information. For instance, the system sets the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variables to hold the OHLC price values of the bar before each execution.
1. It executes the script’s compiled code from start to end using the data available as of the current bar.
1. After the execution ends, the system commits (saves) all necessary data for the current bar to the [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). The script can then access that data from [historical buffers](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) during its executions on subsequent bars by using the [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or the built-in functions that reference past bars internally.

These steps repeat for every successive bar up to the most recent bar. After the runtime system completes this process across the dataset, the script’s committed outputs – such as [plots](https://www.tradingview.com/pine-script-docs/concepts/plots/), [drawings](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), and [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) results – become available to the user.

All the closed bars on which the script executes while loading are historical, because they represent data points that were confirmed before the [event](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) that triggered the loading process. By default, all scripts execute once for each historical bar.

## Executions on historical bars (cont. 2)

TipScripts can identify which bars have a historical state with the [barstate.ishistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.ishistory) variable. Its value is true for every closed bar accessed during the script’s loading time and false for all bars that close afterward. See the [Bar states](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md) page to learn more about barstate.* variables.

Let’s examine a simple indicator to understand how script executions work on historical bars.

The script below calculates the 20-bar moving average of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values and plots the result on the chart. The color of the plot depends on whether the average is above or below the value on the previous bar. The script also increments an executionNum variable to count code executions, then plots the result alongside [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) for comparison. Additionally, it highlights the background of historical bars in orange for visual reference:
