---
title: "Time: Formatting dates and times (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Formatting dates and times (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-41.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-43.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Formatting dates and times (cont. 3).

## Formatting dates and times (cont. 3)

|  Token |  Represents |  Remarks and examples |
|  "y" |  Year |  Use "yy" to include the last two digits of the year (e.g., "00"), or "yyyy" to include the complete year number (e.g., "2000"). |
Use "HH" for the two-digit hour with a leading zero for single-digit values. |
|  "m" |  Minute |  Lowercase "m" for the minute, not to be confused with uppercase "M" for the month.
Use "mm" for the two-digit minute with a leading zero for single-digit values. |
|  "s" |  Second |  Lowercase "s" for the second, not to be confused with uppercase "S" for fractions of a second.
Use "ss" for the two-digit second with a leading zero for single-digit values. |
|  "S" |  Fractions of a second |  Uppercase "S".
 Includes the number of milliseconds in the fractional second ("0" to "999").
 Use "SS" or "SSS" for the two-digit or three-digit millisecond number with leading zeros. |
|  "Z" |  Time zone (UTC offset) |  Uppercase "Z".
 Includes the hour and minute UTC offset value in "HHmm" format, preceded by its sign (e.g., "-0400"). |
|  "z" |  Time zone (abbreviation or name) |  Lowercase "z".
 A single "z" includes the abbreviation of the time zone (e.g., "EDT").
 Use "zzzz" for the time zone’s name (e.g., "Eastern Daylight Time").
It is not a placeholder for the IANA identifier. Use [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone) to retrieve the exchange time zone’s IANA representation. |
|  ":", "/", "-", ".", ",", "(", ")", " " |  Separators |  These characters are separators for formatting tokens.
They appear as they are in the formatted text. (e.g., "01/01/24", "12:30:00", "Jan 1, 2024").
 Some other characters can also act as separators. However, the ones listed are the most common. |

## Formatting dates and times (cont. 4)

|  Token |  Represents |  Remarks and examples |
|  "y" |  Year |  Use "yy" to include the last two digits of the year (e.g., "00"), or "yyyy" to include the complete year number (e.g., "2000"). |
|  "'" |  Escape character |  Characters enclosed within two single quotes appear as they are in the result, even if they otherwise act as formatting tokens. For example, " 'Day' " appears as-is in the resulting “string” instead of listing the day of the year, AM/PM postfix, and year. |

The following example demonstrates how various formatting tokens affect the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function’s result. The script calls the function with different format arguments to create date/time strings from [time](https://www.tradingview.com/pine-script-reference/v6/#var_time), [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow), and [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) timestamps. It displays each format value and the corresponding formatted result in a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) on the last bar:
