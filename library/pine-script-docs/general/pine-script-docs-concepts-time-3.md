---
title: "Time: Time zones (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: Time zones (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-4.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: Time zones (cont. 1).

## Time zones (cont. 1)

The chart time zone is a visual preference that defines how the chart and the time prefixes of [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) represent time values. To set the chart time zone, use the “Timezone” input in the “Symbol” tab of the chart’s settings or click on the current time shown below the chart. The specified time zone does not affect time calculations in Pine scripts because they cannot access this chart information. Although scripts cannot access a chart’s time zone, programmers can provide [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) that users can adjust to match the time zone.

For example, the script below uses [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) to represent the last historical bar’s opening and closing [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) ([time](https://www.tradingview.com/pine-script-reference/v6/#var_time) and [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) values) as date-time strings expressed in the function’s default time zone, the exchange time zone, UTC-0, and a user-specified time zone. It uses a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) to display all four representations in the bottom-right corner of the chart for comparison:

## Time zones (cont. 2)

```
//@version=6
indicator("Time zone comparison demo", overlay = true)

//@variable The time zone of the time values in the last table row.
//          The "string" can contain either UTC offset notation or an IANA time zone identifier.
string timezoneInput = input.string("UTC+4:00", "Time zone")

//@variable A `table` showing strings representing bar times in three preset time zones and a custom time zone.
var table displayTable = table.new(
     position.bottom_right, columns = 3, rows = 5, border_color = chart.fg_color, border_width = 2
 )

//@function Initializes three `displayTable` cells on the `row` that show the `title`, `text1`, and `text2` strings.
tableRow(int row, string title, string text1, string text2, color titleColor = #9b27b066, color infoColor = na) =>
    displayTable.cell(0, row, title, bgcolor = titleColor, text_color = chart.fg_color)
    displayTable.cell(1, row, text1, bgcolor = infoColor,  text_color = chart.fg_color)
    displayTable.cell(2, row, text2, bgcolor = infoColor,  text_color = chart.fg_color)

if barstate.islastconfirmedhistory
    // Draw an empty label to signify the bar that the displayed time strings represent.
    label.new(bar_index, high, color = #9b27b066, size = size.huge)

    //@variable The formatting string for all `str.format_time()` calls. Sets the format of the date-time strings.
    var string formatString = "yyyy-MM-dd  HH:mm:ss"
    // Initialize a header row at the top of the `displayTable`.
    tableRow(0, "", "OPEN time", "CLOSE time", na, #9b27b066)
    // Initialize a row showing the bar's times in the default time zone (no specified `timezone` arguments).
    tableRow(1, "Default", str.format_time(time, formatString), str.format_time(time_close, formatString))
    // Initialize a row showing the bar's times in the exchange time zone (`syminfo.timezone`).
    tableRow(2, "Exchange: " + syminfo.timezone,
         str.format_time(time, formatString, syminfo.timezone),
         str.format_time(time_close, formatString, syminfo.timezone)
     )
    // Initialize a row showing the bar's times in the UTC-0 time zone (using "UTC" as the `timezone` arguments).
    tableRow(3, "UTC-0", str.format_time(time, formatString, "UTC"), str.format_time(time_close, formatString, "UTC"))

    // Initialize a row showing the bar's times in the custom time zone (`timezoneInput`).
    tableRow(
         4, "Custom: " + timezoneInput,
         str.format_time(time, formatString, timezoneInput),
         str.format_time(time_close, formatString, timezoneInput)
     )
```
