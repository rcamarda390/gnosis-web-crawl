---
title: "Time: Expressing time differences"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Expressing time differences."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-43.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-45.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Expressing time differences.

## Expressing time differences

Every [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) represents a specific point in time as the absolute time difference from a fixed historical point (epoch). The specific epoch all UNIX timestamps reference is midnight UTC on January 1, 1970. Programmers can [format](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) UNIX timestamps into readable date-time strings with the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function because it uses the time difference from the UNIX Epoch in its date and time calculations.

In contrast, the difference between two nonzero UNIX timestamps represents the number of milliseconds elapsed from one absolute point to another. The difference does not directly refer to a specific point in UNIX time if neither timestamp in the operation has a value of 0 (corresponding to the UNIX Epoch).

Programmers may want to express the millisecond difference between two UNIX timestamps in other time units, such as seconds, days, etc. Some might assume they can use the difference as the time argument in a [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) call to achieve this result. However, the function always treats its time argument as the time elapsed from the UNIX Epoch to derive a calendar date/time representation in a specific [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). It does not express time differences directly. Therefore, attempting to format timestamp differences rather than timestamps with [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) leads to unintended results.

## Expressing time differences (cont. 1)

For example, the following script calculates the millisecond difference between the current execution time ([timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow)) and the “1M” bar’s closing time (time_close("1M")) for a monthly countdown timer display. It attempts to express the time difference in another format using [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time). It displays the function call’s result in a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), along with the original millisecond difference (timeLeft) and [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) date-time representations of the timestamps.

As we see below, the table shows correct results for the formatted timestamps and the timeLeft value. However, the formatted time difference appears as "1970-01-12T16:47:10-0500". Although the timeLeft value is supposed to represent a difference between timestamps rather than a specific point in time, the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function still treats the value as a UNIX timestamp. Consequently, it creates a “string” expressing the value as a date and time in the UTC-5 time zone:
