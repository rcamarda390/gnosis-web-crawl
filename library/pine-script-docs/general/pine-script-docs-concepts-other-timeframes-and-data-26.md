---
title: "Other timeframes and data: Requestable data (cont. 15)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requestable data (cont. 15)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-27.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requestable data (cont. 15).

## Requestable data (cont. 15)

```
//@version=6
indicator("Requesting chart points demo", "HTF Boxes", true, max_boxes_count = 500)

//@variable The timeframe to request data from.
string higherTimeframe = input.timeframe("1D", "Timeframe")

// Raise a runtime error if the `higherTimeframe` is smaller than the chart's timeframe.
if timeframe.in_seconds(higherTimeframe) < timeframe.in_seconds(timeframe.period)
    runtime.error("The selected timeframe is too small. Choose a higher timeframe.")

//@variable A `chart.point` containing top-left coordinates from the last confirmed bar.
topLeft = chart.point.now(high)[1]
//@variable A `chart.point` containing bottom-right coordinates from the last confirmed bar.
bottomRight = chart.point.from_time(time_close, low)[1]

// Request the last confirmed `topLeft` and `bottomRight` chart points from the `higherTimeframe`.
[requestedTopLeft, requestedBottomRight] = request.security(
     syminfo.tickerid, higherTimeframe, [topLeft, bottomRight], lookahead = barmerge.lookahead_on
 )

// Draw a new box when a new `higherTimeframe` bar starts.
// The box uses the `time` fields from the `requestedTopLeft` and `requestedBottomRight` as x-coordinates.
if timeframe.change(higherTimeframe)
    box.new(
         requestedTopLeft, requestedBottomRight, color.purple, 3,
         xloc = xloc.bar_time, bgcolor = color.new(color.purple, 90)
     )
```

Note that:
- Because we designed this example to request data from [higher timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md), we’ve included a [runtime.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_runtime.error) call that the script executes if the higherTimeframe value represents a lower timeframe than [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period).

#### Collections

## Requestable data (cont. 16)

Pine Script collections ([arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md)) are data structures that contain an arbitrary number of elements with specified types. The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function can retrieve the IDs of [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) whose elements consist of:
- Fundamental types
- [Chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)
- [User-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that satisfy the criteria listed in the [section below](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)

This example below calculates the ratio of a confirmed bar’s high-low range to the range between the highest and lowest prices over 10 bars from a from a specified symbol and timeframe. It uses [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) to hold the values used in the calculations.

## Requestable data (cont. 17)

The script uses a data map with “string” keys and “float” values to store the current bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest), and [ta.lowest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.lowest) results. It passes the map as the expression argument in a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call on each bar to retrieve another map containing the values calculated from the specified context, then assigns that map’s reference to the otherData variable. The script uses the “float” values associated with the “High”, “Low”, “Highest”, and “Lowest” keys of the otherData map to calculate the ratio series that it [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) in the chart pane:
