---
title: "Time: ​time()​ and ​time_close()​ functions (cont. 15)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time()​ and ​time_close()​ functions (cont. 15)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-31.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-33.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time()​ and ​time_close()​ functions (cont. 15).

## ​time()​ and ​time_close()​ functions (cont. 15)

```
//@version=6
indicator("Calculating timestamps at bar offsets demo", overlay = true, behind_chart = false)

//@variable Sets the timeframe for the box timestamp calculations.
string tfInput = input.timeframe("1D", "Higher timeframe")
//@variable The offset on the script's main timeframe (chart timeframe in this example).
int chartOffsetInput = input.int(0, "Chart bar offset", -500)
//@variable The offset on the higher timeframe specified by `tfInput`.
int tfOffsetInput = input.int(1, "HTF offset", -500)

// Create persistent arrays to store opening time, high, and low values for the chart drawings.
var array<int>   times = array.new<int>()
var array<float> highs = array.new<float>()
var array<float> lows  = array.new<float>()

//@variable The opening time of the current bar on the `tfInput` timeframe, with no offset.
int tfOpen0 = time(tfInput)

switch
    // Add a new element to the end of all three arrays if the `tfOpen0` value changes, indicating a new HTF bar.
    ta.change(tfOpen0) > 0 => highs.push(high), lows.push(low), times.push(tfOpen0)
    // Otherwise, set the last element in the `highs` and `lows` arrays to track the period's highest and lowest values.
    times.size() > 0 => highs.set(-1, math.max(highs.last(), high)), lows.set(-1, math.min(lows.last(), low))

if barstate.islastconfirmedhistory and times.size() > 0
    // Get the opening timestamp for the *chart bar* that is `chartOffsetInput` bars back, relative to the current bar.
    int chartTFOpen = time("", bars_back = chartOffsetInput)
    // Draw a line to show the offset bar's position.
    line.new(
        chartTFOpen, low[math.max(chartOffsetInput, 0)],
        chartTFOpen, high[math.max(chartOffsetInput, 0)],
        xloc.bar_time, extend.both, width = 3
    )

    // Get the timestamps of the HTF bar that *contains* the chart bar at `chartOffsetInput`.
    int tfOpen1 = time(tfInput, bars_back = chartOffsetInput)
    int tfClose1 = time_close(tfInput, bars_back = chartOffsetInput)
    // Get the `times` index for `tfOpen1` to retrieve the first offset HTF bar's high and low values.
    int offsetIndex1 = times.binary_search_leftmost(tfOpen1)
    // Draw a box to show the HTF bar that opens at `tfOpen1` and closes at `tfClose1`.
    box.new(
        tfOpen1, highs.get(offsetIndex1), tfClose1, lows.get(offsetIndex1),
        color.blue, xloc = xloc.bar_time, bgcolor = #2196f399, text_color = chart.fg_color,
        text = "Open: " + str.format_time(tfOpen1) + "\n\nClose: " + str.format_time(tfClose1)
    )

    // Get the timestamps of the HTF bar that is `tfOffsetInput` *HTF periods back*, relative to the one that
    // opens at `tfOpen1` and closes at `tfClose1`.
    int tfOpen2 = time(tfInput, bars_back = chartOffsetInput, timeframe_bars_back = tfOffsetInput)
    int tfClose2 = time_close(tfInput, bars_back = chartOffsetInput, timeframe_bars_back = tfOffsetInput)
    // Get the `times` index for `tfOpen2` to retrieve the second offset HTF bar's high and low values.
    int offsetIndex2 = times.binary_search_leftmost(tfOpen2)
    // Draw a box to show the HTF bar that opens at `tfOpen2` and closes at `tfClose2`.
    box.new(
        tfOpen2, highs.get(offsetIndex2), tfClose2, lows.get(offsetIndex2),
        color.purple, xloc = xloc.bar_time, bgcolor = #9c27b099, text_color = chart.fg_color,
        text = "Open: " + str.format_time(tfOpen2) + "\n\nClose: " + str.format_time(tfClose2)
    )

// Color the background of the last historical bar for visual reference.
bgcolor(barstate.islastconfirmedhistory ? color.new(chart.fg_color, 80) : na, title = "Last historical bar highlight")
```
