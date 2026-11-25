---
title: "Chart information: Time series information (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Time series information (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-16.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Time series information (cont. 1).

## Time series information (cont. 1)

Several variables in the barstate namespace hold “series bool” values to indicate the states of each bar in the chart’s dataset or a requested dataset. These variables include the following:
- [barstate.isfirst](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isfirst): Stores true if the current bar is the first available bar, and false otherwise. The value is equivalent to the result of bar_index == 0.
- [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islast): Stores true if the current bar is the last available bar, and false otherwise. The value is equivalent to the result of bar_index == last_bar_index.
- [barstate.isnew](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isnew): Stores true on all historical bars and on the first tick of an open realtime bar. On subsequent ticks within an open bar, the value is false.
- [barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isconfirmed): Stores true if the current bar is closed (confirmed), and false if the bar is open. The runtime system commits (saves) a script’s calculated data to the time series when the value is true.
- [barstate.ishistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.ishistory): Stores true if the current bar is historical, meaning that it closed before the script loaded on the dataset, and false otherwise.
- [barstate.isrealtime](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isrealtime): The opposite of [barstate.ishistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.ishistory). Stores true if the current bar is a realtime bar, which closes after the script loads, and false otherwise.
- [barstate.islastconfirmedhistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islastconfirmedhistory): Stores true on the last available historical bar, and false otherwise.

## Time series information (cont. 2)

Refer to the [Bar states](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md) page to learn more about these variables and how they work. For detailed information about how scripts execute across historical and realtime bars, and how they manage data in the time series based on bar states, refer to the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page.

The following example calculates a volume-weighted average price (VWAP) over periods spanning a specified number of bars. The script resets the VWAP calculation on each bar whose [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value is divisible by the specified period. For instance, with the default input value of 100, the calculation resets on bar 0, 100, 200, and so on. The script plots the VWAP series and highlights the background of each bar on which the reset occurs. Additionally, the script uses the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index), [last_bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_index), and [barstate.ishistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.ishistory) variables to calculate the total number of historical bars, realtime bars, and completed periods, then displays the results in a single-cell [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) on the last bar:
