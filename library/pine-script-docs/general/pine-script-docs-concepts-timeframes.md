---
title: "Timeframes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/timeframes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Timeframes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes-2.md
---

# Timeframes

> Source: https://www.tradingview.com/pine-script-docs/concepts/timeframes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Timeframes.

## Introduction

The timeframe of a chart is sometimes also referred to as its interval or resolution. It is the unit of time represented by one bar on the chart. All standard chart types use a timeframe: “Bars”, “Candles”, “Hollow Candles”, “Line”, “Area” and “Baseline”. One non-standard chart type also uses timeframes: “Heikin Ashi”.

Programmers interested in accessing data from multiple timeframes will need to become familiar with how timeframes are expressed in Pine Script®, and how to use them.

## Introduction (cont. 1)

Timeframe strings come into play in different contexts:
- They must be used in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) when requesting data from another symbol and/or timeframe. See the page on [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) to explore the use of [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security).
- They can be used as an argument to [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions, to return the time of a higher timeframe bar. This, in turn, can be used to detect changes in higher timeframes from the chart’s timeframe without using [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security). See the [Testing for changes in higher timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section to see how to do this.
- The [input.timeframe()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.timeframe) function provides a way to allow script users to define a timeframe through a script’s “Inputs” tab (see the [Timeframe input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) section for more information).
- The [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement has an optional timeframe parameter that can be used to provide multi-timeframe capabilities to simple scripts without using [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security).

## Introduction (cont. 2)

- Many built-in variables provide information on the timeframe used by the chart the script is running on. See the [Chart timeframe](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md) section for more information on them, including [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) which returns a string in Pine Script’s timeframe specification format.

## Timeframe string specifications

Timeframe strings follow these rules:
-

They are composed of the multiplier and the timeframe unit, e.g., “1S”, “30” (30 minutes), “1D” (one day), “3M” (three months).
-

The unit is represented by a single letter, with no letter used for minutes: “T” for ticks, “S” for seconds, “D” for days, “W” for weeks, and “M” for months.
-

When no multiplier is used, 1 is assumed: “S” is equivalent to “1S”, “D” to “1D”, etc. If only “1” is used, it is interpreted as 1 minute, since no unit letter identifier is used for minutes.
-

There is no “hour” unit; “1H” is not valid. The correct format for one hour is “60” (remember no unit letter is specified for minutes).
-

The valid multipliers vary for each timeframe unit:
  - For ticks, only the discrete 1, 10, 100, and 1000 multipliers are valid.
  - For seconds, only the discrete 1, 5, 10, 15, 30, and 45 multipliers are valid.
  - For minutes, 1 to 1440.
  - For days, 1 to 365.
  - For weeks, 1 to 52.
  - For months, 1 to 12.
