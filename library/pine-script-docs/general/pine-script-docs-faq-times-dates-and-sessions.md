---
title: "Times, dates, and sessions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Times, dates, and sessions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-2.md
---

# Times, dates, and sessions

> Source: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Times, dates, and sessions.

## How can I get the time of the first bar in the dataset?

The following example script initializes a variable using the [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) keyword on the first bar and then never updates it again. The variable stores the value of the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) built-in variable, which represents the time of the bar open in [UNIX format](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) (milliseconds since 00:00:00 UTC on 1 January 1970).

```
//@version=6
indicator('Time at first bar')
// Capture the time of the first bar in the dataset.
var int t = time
plot(t)
```

## How can I convert a time to a date-time string?

The built-in function [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) translates a UNIX timestamp into a string representation of date and time. In the following example script, we provide four distinct methods to obtain the date-time string, two of which offset the date and time into the future. To improve readability, we use a custom function, timeToString(), which calls [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) and applies a consistent format, instead of specifying the format for every function call.

The format "YYYY.MM.dd @ HH:mm:ss" is similar to the ISO 8601 date and time representation, but with periods to separate parts of the date, and an @ symbol between the date and time. For more formatting customization options, consult the [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) documentation.

## How can I convert a time to a date-time string? (cont. 1)

```
//@version=6
indicator("Time to string example")

//@function Converts a timestamp into a formatted date-time string.
timeToString(int t) =>
    str.format_time(t, format = "YYYY.MM.dd @ HH:mm:ss")

// Capture the time of the first bar in the dataset.
var int firstBarTime = time

// Create a new table on the first bar only.
var table tbl = table.new(position.middle_right, 1, 1)

// On the first bar, build the table cell.
if barstate.isfirst
    table.cell(
        tbl, 0, 0, "", bgcolor = color.yellow, text_color = color.black,
        text_halign = text.align_left, text_font_family = font.family_monospace
    )

// On the last bar, build display text and populate the table.
else if barstate.islast
    string txt = str.format(
        "Date/time at bar_index = 0               {0}"
        + "\nCurrent Date/time                        {1}"
        + "\nDate/time 4 days from current time       {2}"
        + "\nDate/time at beginning of last bar       {3}"
        + "\nDate/time 4 days after last bar''s start: {4}",
        timeToString(firstBarTime),
        timeToString(timenow),
        timeToString(
            timestamp(
                year(timenow), month(timenow), dayofmonth(timenow) + 4, hour(timenow),
                minute(timenow), second(timenow)
            )
        ),
        timeToString(time),
        timeToString(timestamp(year, month, dayofmonth + 4))
    )
    table.cell_set_text(tbl, 0, 0, txt)
```
