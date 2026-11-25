---
title: "Chart information: Time series information (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Time series information (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-18.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Time series information (cont. 5).

## Time series information (cont. 5)

Pine Script also features several built-in variables that access time information for the bars on the chart or a requested dataset:
- The [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) and [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) variables hold [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representing the current bar’s opening and closing times, respectively.
- The [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) variable stores a UNIX timestamp representing the opening time of the last available bar.
- The [time_tradingday](https://www.tradingview.com/pine-script-reference/v6/#var_time_tradingday) variable holds a UNIX timestamp representing the starting time of the trading day to which the current bar belongs.
- The [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) variable stores the UNIX timestamp of the script’s latest execution.
- The [year](https://www.tradingview.com/pine-script-reference/v6/#var_year), [month](https://www.tradingview.com/pine-script-reference/v6/#var_month), [weekofyear](https://www.tradingview.com/pine-script-reference/v6/#var_weekofyear), [dayofmonth](https://www.tradingview.com/pine-script-reference/v6/#var_dayofmonth), [dayofweek](https://www.tradingview.com/pine-script-reference/v6/#var_dayofweek), [hour](https://www.tradingview.com/pine-script-reference/v6/#var_hour), [minute](https://www.tradingview.com/pine-script-reference/v6/#var_minute), and [second](https://www.tradingview.com/pine-script-reference/v6/#var_second) variables store [calendar-based](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) values derived from the current bar’s opening time. The values are expressed in the [exchange time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md).

## Time series information (cont. 6)

- The [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.left_visible_bar_time) and [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) variables store UNIX timestamps representing the opening times of the leftmost and rightmost visible chart bars.

Refer to the [Time](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) page for detailed information about these variables and examples of how they work.
