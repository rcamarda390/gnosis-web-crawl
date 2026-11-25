---
title: "Strings: Formatting strings (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Formatting strings (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-14.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Formatting strings (cont. 6).

## Formatting strings (cont. 6)

Note that:
- In contrast to [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring), the [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) function does not directly support the preset formats defined by the format.* constants ([format.mintick](https://www.tradingview.com/pine-script-reference/v6/#const_format.mintick), [format.percent](https://www.tradingview.com/pine-script-reference/v6/#const_format.percent), and [format.volume](https://www.tradingview.com/pine-script-reference/v6/#const_format.volume)). To use those formats on numeric values in a formatted string, convert the values with [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) first, then use the resulting strings in the [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) call.

The [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) function’s formatString also supports placeholders with the date or time modifier, which can format an “int” [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) into a UTC date or time. For example, this line of code creates a string representing the current bar’s opening timestamp as a date and time in the [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Combined_date_and_time_representations) standard format:

```
string formattedTime = str.format("{0,date,yyyy-MM-dd}T{0,time,HH:mm:ssZ}", time)
```

## Formatting strings (cont. 7)

However, [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) cannot express dates and times in other time zones. It uses UTC+0 exclusively. The specialized [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) function is more optimal for constructing date-time strings, because it can express dates and times in any time zone. See the [Formatting dates and times](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section of the [Time](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) page to learn more about this function and the available formatting tokens.

## Custom representations

All built-in functions that create “string” values to represent data support a limited subset of built-in types. They do not support “color” values or objects of most reference types (e.g., [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md)). Programmers can, however, use custom logic and formatting to create “string” representations of data that the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) or [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) functions cannot express as strings directly.

For example, this script demonstrates two ways to represent a “color” value as a string based on its red, green, blue, and transparency components. The first method formats the color components directly. The second calculates and formats each component’s hexadecimal form. The script displays the results of both custom formats in a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on the last historical bar.

After creating the label object, the script also uses [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) to create formatted text containing the label’s x, y, and text properties and display the result in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane:
