---
title: "Chart information: Time series information (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Time series information (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-17.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Time series information (cont. 3).

## Time series information (cont. 3)

```
//@version=6
indicator("`*bar_index` and `barstate.*` demo", overlay = true, behind_chart = false)

//@variable The total number of bars in each VWAP calculation.
int periodInput = input.int(100, "VWAP period", 2)

//@variable Is `true` once every `periodInput` bars, starting from bar 0, and `false` otherwise.
bool resetVWAP = bar_index % periodInput == 0
//@variable The VWAP for the current period. The calculation resets each time the specified number of bars elapses.
float vwap = ta.vwap(hlc3, resetVWAP)

// This `if` structure's scope executes on the last bar.
// The condition `bar_index == last_bar_index` is equivalent to `barstate.islast`.
if bar_index == last_bar_index
    //@variable References a single-cell table that displays bar and period information in the top-right corner.
    var table infoTable = table.new(position.top_right, 1, 1)
    //@variable The initial total bars if the last bar is historical, and one less than the total otherwise.
    var int historicalBars = barstate.ishistory ? bar_index + 1 : bar_index
    //@variable A formatted string containing bar and VWAP period information.
    string displayText = str.format(
        "Historical bars: {0}\nRealtime bars: {1}\nVWAP period: {2} bars\nComplete periods on chart: {3}",
        historicalBars, bar_index + 1 - historicalBars, periodInput, int(bar_index / periodInput)
    )
    // Display the text from the `displayText` string in the table's cell.
    infoTable.cell(0, 0, displayText, text_color = #000000, bgcolor = #2196f3)

// Plot the `vwap` series and highlight the background on each calculation reset.
plot(vwap, "Periodic VWAP", linewidth = 3)
bgcolor(resetVWAP ? #ff98004d : na, title = "VWAP reset highlight")

```

## Time series information (cont. 4)

Note that:
- On the first bar where the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) and [last_bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_index) values are equal, the script checks the value of the [barstate.ishistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.ishistory) variable to determine whether that bar is historical. If the value is true, the total number of historical bars is one greater than the bar index on that bar. Otherwise, the number of historical bars equals the bar index. As new bars become available, the script counts the number of realtime bars by subtracting the historical total from the value of bar_index + 1.
- The script counts the total number of completed VWAP periods by dividing the latest [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value by the input period, then rounding the result down to the nearest integer.
