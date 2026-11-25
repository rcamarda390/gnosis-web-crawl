---
title: "Chart information: Chart timeframe (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Chart timeframe (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-7.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Chart timeframe (cont. 5).

## Chart timeframe (cont. 5)

The following timeframe.* variables store “simple bool” values to indicate the unit of the timeframe referenced by [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period):
- [timeframe.isticks](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.isticks): Stores true if the current timeframe is a tick-based timeframe (e.g., "10T"), and false otherwise.
- [timeframe.isseconds](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.isseconds): Stores true if the current timeframe is a second-based timeframe (e.g., "30S"), and false otherwise.
- [timeframe.isminutes](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.isminutes): Stores true if the current timeframe is an intraday timeframe in minutes ("1" to "1440"), and false otherwise.
- [timeframe.isintraday](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.isintraday): Stores true if the current timeframe is any intraday timeframe (minutes, seconds, or ticks), and false otherwise.
- [timeframe.isdaily](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.isdaily): Stores true if the current timeframe is day-based ("1D" to "365D"), and false otherwise.
- [timeframe.isweekly](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.isweekly): Stores true if the current timeframe is week-based ("1W" to "52W"), and false otherwise.
- [timeframe.ismonthly](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.ismonthly): Stores true if the current timeframe is month-based ("1M" to "12M"), and false otherwise.
- [timeframe.isdwm](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.isdwm): Stores true if the current timeframe is expressed in days, weeks, or months, and false otherwise.

## Chart timeframe (cont. 6)

The example below uses these variables to construct a custom representation of the chart’s timeframe. On the first bar, the script uses multiple timeframe.is* variables in a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) statement to retrieve a string representing the chart timeframe’s unit, then creates a formatted string using the result and the value of [timeframe.multiplier](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.multiplier). It displays the final text in a single-cell [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) in the chart’s top-right corner:

```
//@version=6
indicator("Timeframe multiplier and unit variables demo", overlay = true, behind_chart = false)

//@variable References a single-cell `table` object that displays the chart's timeframe in the top-right corner.
var table displayTable = table.new(position.top_right, 1, 1, color.blue)

if barstate.isfirst
    //@variable A string that describes the unit of the chart's timeframe.
    string unitsStr = switch
        timeframe.isticks   => "tick"
        timeframe.isseconds => "second"
        timeframe.isminutes => "minute"
        timeframe.isdaily   => "day"
        timeframe.isweekly  => "week"
        => "month"
    //@variable A formatted string that contains the timeframe's multiplier and unit descriptor.
    string displayStr = str.format(
        "Chart timeframe: {0,number,#} {1}{2}",
        timeframe.multiplier, unitsStr, timeframe.multiplier > 1 ? "s" : ""
    )
    // Initialize the table's cell to display the text from the `displayStr` value.
    displayTable.cell(0, 0, displayStr, text_color = color.white, text_size = 24)

```

Refer to the [Timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md) page to learn more about the timeframe.* built-ins and how to use them.

## Session information

Pine Script includes multiple built-in variables that can retrieve information about an intraday dataset’s session, which refers to the days and the times of day in which trading data is available. These variables represent session information for the current chart’s dataset, or for a requested dataset if the script uses them in the expression argument of a request.*() function call.
