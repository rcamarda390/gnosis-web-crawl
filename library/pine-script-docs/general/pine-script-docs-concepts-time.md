---
title: "Time"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-2.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time.

## Introduction

In Pine Script®, the following key aspects apply when working with date and time values:
- UNIX timestamp: The native format for time values in Pine, representing the absolute number of milliseconds elapsed since midnight [UTC](https://en.wikipedia.org/wiki/Coordinated_Universal_Time) on 1970-01-01. Several built-ins return UNIX timestamps directly, which users can [format](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) into readable dates and times. See the [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section below for more information.
- Exchange time zone: The [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) of the instrument’s exchange. All [calendar-based variables](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) hold values expressed in the exchange time zone, and all built-in function overloads that have a timezone parameter use this time zone by default.
- Chart time zone: The time zone the chart and [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) message prefixes use to express time values. Users can set the chart time zone using the “Timezone” input in the “Symbol” tab of the chart’s settings. This setting only changes the display of dates and times on the chart and the times that prefix logged messages. It does not affect the behavior of Pine scripts because they cannot access a chart’s time zone information.

## Introduction (cont. 1)

- timezone parameter: A “string” parameter of time-related functions that specifies the time zone used in their calculations. For [calendar-based functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), such as [dayofweek()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofweek), the timezone parameter determines the time zone of the returned value. For functions that return UNIX timestamps, such as [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time), the specified timezone defines the time zone of other applicable parameters, e.g., session. See the [Time zone strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section to learn more.

## UNIX timestamps

[UNIX time](https://en.wikipedia.org/wiki/Unix_time) is a standardized date and time representation that measures the number of non-leap seconds elapsed since January 1, 1970 at 00:00:00 [UTC](https://en.wikipedia.org/wiki/Coordinated_Universal_Time) (the UNIX Epoch), typically expressed in seconds or smaller time units. A UNIX time value in Pine Script is an “int” timestamp representing the number of milliseconds from the UNIX Epoch to a specific point in time.

Because a UNIX timestamp represents the number of consistent time units elapsed from a fixed historical point (epoch), its value is time zone-agnostic. A UNIX timestamp in Pine always corresponds to the same distinct point in time, accurate to the millisecond, regardless of a user’s location.

For example, the UNIX timestamp 1723472500000 always represents the time 1,723,472,500,000 milliseconds (1,723,472,500 seconds) after the UNIX Epoch. This timestamp’s meaning does not change relative to any [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md).

To format an “int” UNIX timestamp into a readable date/time “string” expressed in a specific time zone, use the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function. The function does not modify UNIX timestamps. It simply represents timestamps in a desired human-readable format.

For instance, the function can represent the UNIX timestamp 1723472500000 as a “string” in several ways, depending on its format and timezone arguments, without changing the absolute point in time that it refers to. The simple script below calculates three valid representations of this timestamp and displays them in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane:
