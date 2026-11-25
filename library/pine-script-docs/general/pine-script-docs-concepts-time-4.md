---
title: "Time: Time zones (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Time zones (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-5.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Time zones (cont. 3).

## Time zones (cont. 3)

Note that:
- The [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on the chart signifies which bar’s times the displayed strings represent.
- The “Default” and “Exchange” rows in the table show identical results because [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone) is the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function’s default timezone argument.
- The exchange time zone on our example chart appears as "America/New_York", the [IANA identifier](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) for the NASDAQ exchange’s time zone. It represents UTC-4 or UTC-5, depending on the time of year. See the [next section](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) to learn more about time zone strings.

## Time zone strings

All built-in functions with a timezone parameter accept a “string” argument specifying the [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) they use in their calculations. These functions can accept time zone strings in either of the following formats:
- UTC (or GMT) offset notation, e.g., "UTC-5", "UTC+05:30", "GMT+0100"
- IANA database notation, e.g., "America/New_York", "Asia/Calcutta", "Europe/Paris"

The [IANA time zone database](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) reference page lists possible time zone identifiers and their respective UTC offsets. The listed identifiers are valid as timezone arguments.

Note that various time zone strings expressed in UTC or IANA notation can represent the same offset from Coordinated Universal Time. For instance, these strings all represent a local time three hours ahead of UTC:
- "UTC+3"
- "GMT+03:00"
- "Asia/Kuwait"
- "Europe/Moscow"
- "Africa/Nairobi"

For the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function and the functions that calculate calendar-based values from a [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), including [month()](https://www.tradingview.com/pine-script-reference/v6/#fun_month), [dayofweek()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofweek), and [hour()](https://www.tradingview.com/pine-script-reference/v6/#fun_hour), the “string” passed to the timezone parameter changes the returned value’s calculation to express the result in the specified time zone. See the [Formatting dates and times](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) and [Calendar-based functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) sections for more information.
