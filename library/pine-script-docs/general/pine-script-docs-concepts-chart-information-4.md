---
title: "Chart information: Chart timeframe (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Chart timeframe (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-5.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Chart timeframe (cont. 1).

## Chart timeframe (cont. 1)

The timeframe strings stored by these variables contain a number representing a quantity (multiplier) followed by a single letter representing the time unit. For all intraday timeframes that Pine expresses in minutes, the timeframe string contains a multiplier without a unit postfix. For example, "1D" represents the one-day timeframe, "5" represents the five-minute timeframe, "60" represents the one-hour (60-minute) timeframe, and "3M" represents the three-month timeframe. See the [Timeframe string specifications](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md) section of the [Timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md) page to learn more.

Multiple built-in functions feature a timeframe parameter that accepts a valid timeframe string. Scripts can pass the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) or [timeframe.main_period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.main_period) variable to this parameter to use the chart’s timeframe in the calculations.

## Chart timeframe (cont. 2)

For example, the following script uses the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) variable in calls to the [time() and time_close() functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) to retrieve the [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) of the current bar’s opening time and the previous bar’s closing time, then measures the difference between the two timestamps to identify time gaps in the chart’s bars. It also uses the variable in a call to [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds) to retrieve the typical number of seconds represented by the timeframe, then uses the result to express the time difference as an approximate number of bars. Each time that the script detects a gap, it displays [formatted text](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) containing the gap’s size in minutes and bars, the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) value, and the number of bars elapsed since the previous gap in a [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) at the current bar’s high:
