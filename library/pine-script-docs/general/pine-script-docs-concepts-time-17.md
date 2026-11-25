---
title: "Time: Calendar-based variables"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Calendar-based variables."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-18.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Calendar-based variables.

## Calendar-based variables

The [year](https://www.tradingview.com/pine-script-reference/v6/#var_year), [month](https://www.tradingview.com/pine-script-reference/v6/#var_month), [weekofyear](https://www.tradingview.com/pine-script-reference/v6/#var_weekofyear), [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth), [dayofweek](https://www.tradingview.com/pine-script-reference/v6/#var_dayofweek), [hour](https://www.tradingview.com/pine-script-reference/v6/#var_hour), [minute](https://www.tradingview.com/pine-script-reference/v6/#var_minute), and [second](https://www.tradingview.com/pine-script-reference/v6/#var_second) variables hold calendar-based “int” values calculated from the current bar’s opening time, expressed in the [exchange time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). These variables reference the same values that [calendar-based functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) return when they use the default timezone argument and [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) as the time argument. For instance, the [year](https://www.tradingview.com/pine-script-reference/v6/#var_year) variable holds the same value that a year(time) call returns.

Programmers can use these calendar-based variables for several purposes, such as:
- Identifying a bar’s opening date and time.
- Passing the variables to the [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function to calculate [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md).
- Testing when date/time values or ranges occur in a data feed.

## Calendar-based variables (cont. 1)

One of the most common use cases for these variables is checking for date or time ranges to control when a script displays visuals or executes calculations. This simple example inspects the [year](https://www.tradingview.com/pine-script-reference/v6/#var_year) variable to determine when to plot a visible value. If the [year](https://www.tradingview.com/pine-script-reference/v6/#var_year) is 2022 or higher, the script plots the bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close). Otherwise, it plots [na](https://www.tradingview.com/pine-script-reference/v6/#var_na):

```
//@version=6
indicator("`year` demo", overlay = true)

// Plot the `close` price on bars that open in the `year` 2022 onward. Otherwise, plot `na` to display nothing.
plot(year >= 2022 ? close : na, "`close` price (year 2022 and later)", linewidth = 3)
```

When using these variables in conditions that isolate specific dates or times rather than ranges, it’s crucial to consider that certain conditions might not detect some occurrences of the values due to a chart’s timeframe, the opening times of chart bars, or the symbol’s active session.

For instance, suppose we want to detect when the first calendar day of each month occurs on the chart. Intuitively, one might consider simply checking when the [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth) value equals 1. However, this condition only identifies when a bar opens on a month’s first day. The bars on some charts can open and close in different months. Additionally, a chart bar might not contain the first day of a month if the market is closed on that day. Therefore, we must create extra conditions that work in these scenarios to identify the first day in any month on the chart.
