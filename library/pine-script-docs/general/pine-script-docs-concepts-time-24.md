---
title: "Time: Time functions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Time functions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-25.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Time functions.

## Time functions

Pine Script features several built-in functions that scripts can use to retrieve, calculate, and express time values:
- The [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions allow scripts to retrieve [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) for the opening and closing times of bars within a session on a specified timeframe, without requiring request.*() function calls.
- The [year()](https://www.tradingview.com/pine-script-reference/v6/#fun_year), [month()](https://www.tradingview.com/pine-script-reference/v6/#fun_month), [weekofyear()](https://www.tradingview.com/pine-script-reference/v6/#fun_weekofyear), [dayofmonth()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofmonth), [dayofweek()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofweek), [hour()](https://www.tradingview.com/pine-script-reference/v6/#fun_hour), [minute()](https://www.tradingview.com/pine-script-reference/v6/#fun_minute), and [second()](https://www.tradingview.com/pine-script-reference/v6/#fun_second) functions calculate calendar-based values, expressed in a specified [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), from a UNIX timestamp.
- The [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function calculates a UNIX timestamp from a specified calendar date and time.
- The [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function formats a UNIX timestamp into a human-readable date/time “string”, expressed in a specified time zone. The [Formatting dates and times](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section below provides detailed information about formatting timestamps with this function.

## Time functions (cont. 1)

- The [input.time()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.time) function returns a UNIX timestamp corresponding to the user-specified date and time, and the [input.session()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.session) function returns a valid [time-based session string](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) corresponding to the user-specified start and end times. See the [Time input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) and [Session input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) sections of the [Inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) page to learn more about these functions.

## ​time()​ and ​time_close()​ functions

The [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions return [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representing the opening and closing times of bars on a specified timeframe. Both functions can filter their returned values based on a given [session](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) in a specific [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). They each have the following signatures:

```

functionName(timeframe, session, bars_back, timeframe_bars_back) → series int

functionName(timeframe, session, timezone, bars_back, timeframe_bars_back) → series int
```
