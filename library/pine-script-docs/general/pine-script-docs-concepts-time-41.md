---
title: "Time: Formatting dates and times (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Formatting dates and times (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-40.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-42.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Formatting dates and times (cont. 1).

## Formatting dates and times (cont. 1)

The [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function does not have this limitation, as it can calculate dates and times in any time zone correctly without changing the meaning of a UNIX timestamp. In addition, unlike [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format), it is optimized specifically for processing time values. Therefore, we recommend that programmers use [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) instead of [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) to format UNIX timestamps into readable dates and times.

A [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) call’s format argument determines the time information its returned value contains. The function treats characters and sequences in the argument as formatting tokens, which act as placeholders for values in the returned date/time “string”. The following table outlines the most commonly used formatting tokens and explains what each represents:

## Formatting dates and times (cont. 2)

|  Token |  Represents |  Remarks and examples |
|  "y" |  Year |  Use "yy" to include the last two digits of the year (e.g., "00"), or "yyyy" to include the complete year number (e.g., "2000"). |
|  "M" |  Month |  Uppercase "M" for the month, not to be confused with lowercase "m" for the minute.
Use "MM" to include the two-digit month number with a leading zero for single-digit values (e.g., "01"), "MMM" to include the three-letter abbreviation of month (e.g., "Jan"), or "MMMM" for the full month name (e.g., "January"). |
|  "d" |  Day of the month |  Lowercase "d".
Includes the numeric day of the month ("1" to "31").
 Use "dd" for the two-digit day number with a leading zero for single-digit values.
It is not a placeholder for the day number of the week (1-7). Use [dayofweek()](https://www.tradingview.com/pine-script-reference/v6/#fun_dayofweek) to calculate that value. |
|  "D" |  Day of the year |  Uppercase "D".
 Includes the numeric day of the year ("1" to "366").
 Use "DD" or "DDD" for the two-digit or three-digit day number with leading zeros. |
|  "E" |  Day of the week |  Includes the abbreviation of the weekday name (e.g., "Mon").
 Use "EEEE" for the weekday’s full name (e.g., "Monday") |
|  "w" |  Week of the year |  Lowercase "w".
Includes the week number of the year ("1" to "53").
Use "ww" for the two-digit week number with a leading zero for single-digit values. |
|  "W" |  Week of the month |  Uppercase "W".
Includes the week number of the month ("1" to "5"). |
|  "a" |  AM/PM postfix |  Lowercase "a".
Includes "AM" if the time of day is before noon, "PM" otherwise. |
|  "h" |  Hour in the 12-hour format |  Lowercase "h".
The included hour number from this token ranges from "0" to "11".
Use "hh" for the two-digit hour with a leading zero for single-digit values. |
|  "H" |  Hour in the 24-hour format |  Uppercase "H".
The included hour number from this token ranges from "0" to "23".
