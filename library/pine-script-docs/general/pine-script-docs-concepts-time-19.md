---
title: "Time: Calendar-based variables (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Calendar-based variables (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-20.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Calendar-based variables (cont. 4).

## Calendar-based variables (cont. 4)

Note that:
- The script calls the [month()](https://www.tradingview.com/pine-script-reference/v6/#fun_month) function with [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) as the time argument to calculate each bar’s closing month for the containsFirst condition.
- The dayofweek.* namespace contains variables that hold each possible [dayofweek](https://www.tradingview.com/pine-script-reference/v6/#var_dayofweek) value, e.g., [dayofweek.sunday](https://www.tradingview.com/pine-script-reference/v6/#const_dayofweek.sunday) has a constant value of 1 and [dayofweek.saturday](https://www.tradingview.com/pine-script-reference/v6/#const_dayofweek.saturday) has a constant value of 7. The script compares [dayofweek](https://www.tradingview.com/pine-script-reference/v6/#var_dayofweek) to these variables in a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure to determine the weekday name shown inside each [label](https://www.tradingview.com/pine-script-reference/v6/#type_label).
- To detect the first opening time in a monthly timeframe, not strictly the first day in a calendar month, use ta.change(time("1M")) > 0 or timeframe.change("1M") instead of conditions based on these variables. See the [Testing for changes in higher timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section to learn more.

## ​last_bar_time​

The [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) variable holds a [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representing the last available bar’s opening time. It is similar to [last_bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_index), which references the latest bar index. On historical bars, [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) consistently references the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) value of the last bar available when the script first loads on the chart. The only time the variable’s value updates across script executions is when a new realtime bar opens.

The following script uses the [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) variable to get the opening timestamp of the last chart bar during its execution on the first bar. It displays the UNIX timestamp and a [formatted date and time](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) using a single-cell [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) created only on that bar. When the script executes on the last available bar, it creates a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) to show the bar’s [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) value and its formatted representation for visual comparison.

As the chart below shows, both drawings display identical times, verifying that [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) correctly references the last bar’s [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) value on previous historical bars:
