---
title: "Time: ​timestamp()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​timestamp()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-36.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-38.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​timestamp()​.

## ​timestamp()​

The [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function calculates a [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) from a specified calendar date and time. It has the following three signatures:

```

timestamp(year, month, day, hour, minute, second) → simple/series int

timestamp(timezone, year, month, day, hour, minute, second) → simple/series int

timestamp(dateString) → const int
```

The first two signatures listed include year, month, day, hour, minute, and second parameters that accept “int” values defining the calendar date and time. A [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) call with either signature must include year, month, and day arguments. The other parameters are optional, each with a default value of 0. Both signatures can return either “simple” or “series” values, depending on the [qualified types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of the specified arguments.

The primary difference between the first two signatures is the timezone parameter, which accepts a [time zone string](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) that determines the [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) of the date and time specified by the other parameters. If a [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) call with “int” calendar arguments does not include a timezone argument, it uses the exchange time zone ([syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone)) by default.

## ​timestamp()​ (cont. 1)

The third signature listed has only one parameter, dateString, which accepts a “string” representing a valid calendar date (e.g., "20 Aug 2024"). The value can also include the time of day and time zone (e.g., "20 Aug 2024 00:00:00 UTC+0"). If the dateString argument does not specify the time of day, the [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) call considers the time 00:00 (midnight).

Unlike the other two signatures, the default time zone for the third signature is GMT+0. It does not use the exchange time zone by default because it interprets time zone information from the dateString directly. Additionally, the third signature is the only one that returns a “const int” value. As shown in the [Time input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) section of the [Inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) page, programmers can use this overload’s returned value as the defval argument in an [input.time()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.time) function call.

When using the [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function, it’s crucial to understand how time zone information affects its calculations. The absolute point in time represented by a specific calendar date depends on its time zone, as an identical date and time in various time zones can refer to different amounts of time elapsed since the UNIX Epoch. Therefore, changing the time zone of the calendar date and time in a [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) call can change its returned [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md).
