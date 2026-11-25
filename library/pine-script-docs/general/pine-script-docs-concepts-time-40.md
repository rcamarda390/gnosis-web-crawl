---
title: "Time: ​timestamp()​ (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​timestamp()​ (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-39.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-41.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​timestamp()​ (cont. 4).

## ​timestamp()​ (cont. 4)

Note that:
- The [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) date-time strings express results in the exchange time zone because the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function uses [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone) as the default timezone argument. The formatted values on our example chart show the offset string "-0500" because NASDAQ’s time zone (“America/New_York”) follows UTC-5 during standard time.
- The formatted strings on the first and fourth rows show the date and time five hours before January 1, 2021, because the [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) calls evaluated the date in UTC and the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) calls used a time zone five hours behind UTC.
- On our chart, the second and third rows have matching timestamps because both corresponding [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) calls evaluated the date in the “America/New_York” time zone. The two rows would show different results if we applied the script to a symbol with a different exchange time zone.

## Formatting dates and times

Programmers can format [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) into human-readable dates and times, expressed in specific [time zones](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), using the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function. The function has the following signature:

```

str.format_time(time, format, timezone) → series string
```

Where:
- The time parameter specifies the “int” UNIX timestamp to express as a readable time.
- The format parameter accepts a “string” consisting of formatting tokens that determine the returned information. If the function call does not include a format argument, it uses the [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) standard format: "yyyy-MM-dd'T'HH:mm:ssZ". See the table below for a list of valid tokens and the information they represent.
- The timezone parameter determines the time zone of the formatted result. It accepts a [time zone string](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) in UTC or IANA notation. If the call does not specify a timezone, it uses the exchange time zone ([syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone)).

The general-purpose [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) function can also format UNIX timestamps into readable dates and times. However, the function cannot express time information in different time zones. It always expresses dates and times in UTC+0. In turn, using this function to format timestamps often results in erroneous practices, such as mathematically modifying a timestamp to try and represent the time in another time zone. However, a UNIX timestamp is a unique, time zone-agnostic representation of a specific point in time. As such, modifying a UNIX timestamp changes the absolute time it represents rather than expressing the same time in a different time zone.
