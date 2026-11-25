---
title: "Time: UNIX timestamps (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: UNIX timestamps (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-3.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: UNIX timestamps (cont. 1).

## UNIX timestamps (cont. 1)

```
//@version=6
indicator("UNIX timestamps demo")

//@variable A UNIX time value representing the specific point 1,723,472,500,000 ms after the UNIX Epoch.
int unixTimestamp = 1723472500000

// These are a few different ways to express the `unixTimestamp` in a relative, human-readable format.
// Despite their format and time zone differences, all the calculated strings represent the SAME distinct point:
string isoExchange  = str.format_time(unixTimestamp)
string utcDateTime  = str.format_time(unixTimestamp, "MM/dd/yyyy HH:mm:ss.S", "UTC+0")
string utc4TimeDate = str.format_time(unixTimestamp, "hh:mm:ss a, MMMM dd, yyyy z", "UTC+4")

// Log the `unixTimestamp` and the custom "string" representations on the first bar.
if barstate.isfirst
    log.info(
        "\nUNIX time (ms): {0, number, #}\nISO 8601 representation (Exchange time zone): {1}"
        + "\nCustom date and time representation (UTC+0 time zone): {2}"
        + "\nCustom time and date representation (UTC+4 time zone): {3}",
        unixTimestamp, isoExchange, utcDateTime, utc4TimeDate
    )
```

Note that:
- The value enclosed within square brackets in the logged message is an automatic prefix representing the historical time of the [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) call in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format, expressed in the [chart time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md).
- The script [concatenates](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) three [literal strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) to create one long formatString argument for the [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) call.

See the [Formatting dates and times](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section to learn more about representing UNIX timestamps with formatted strings.

## Time zones

A [time zone](https://en.wikipedia.org/wiki/Time_zone) is a geographic region with an assigned local time. The specific time within a time zone is consistent throughout the region. Time zone boundaries typically relate to a location’s longitude. However, in practice, they tend to align with administrative boundaries rather than strictly following longitudinal lines.

The local time within a time zone depends on its defined offset from [Coordinated Universal Time (UTC)](https://en.wikipedia.org/wiki/Coordinated_Universal_Time), which can range from UTC-12:00 (12 hours behind UTC) to UTC+14:00 (14 hours ahead of UTC). Some regions maintain a consistent offset from UTC, and others have an offset that changes over time due to [daylight saving time (DST)](https://en.wikipedia.org/wiki/Daylight_saving_time) and other factors.

Two primary time zones apply to data feeds and TradingView charts: the exchange time zone and the chart time zone.

The exchange time zone represents the time zone of the current symbol’s exchange, which Pine scripts can access with the [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone) variable. [Calendar-based variables](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), such as [month](https://www.tradingview.com/pine-script-reference/v6/#var_month), [dayofweek](https://www.tradingview.com/pine-script-reference/v6/#var_dayofweek), and [hour](https://www.tradingview.com/pine-script-reference/v6/#var_hour), always hold values expressed in the exchange time zone, and all time function overloads that have a timezone parameter use this time zone by default.
