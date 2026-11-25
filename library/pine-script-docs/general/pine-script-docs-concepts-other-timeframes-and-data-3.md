---
title: "Other timeframes and data: ​gaps​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​gaps​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-4.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​gaps​.

## ​gaps​

When using a request.*() function to retrieve data from another context, the data might not come in on each new bar as it would with the current chart. The gaps parameter of a request.*() function controls how the function responds to nonexistent values in the requested series.

NoteThe timeframe_gaps parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement is similar to the gaps parameter for request.*() functions. When the declaration statement includes a timeframe argument, causing the script to evaluate its code using data from a specific timeframe, the timeframe_gaps parameter specifies how the script handles nonexistent values on each chart bar.

Suppose we have a script that requests hourly data for the chart’s symbol using [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) executing on a 1-minute chart. The function call returns new values only on the 1-minute bars that cover the opening or closing times of the symbol’s hourly bars. On other chart bars, we can decide whether the function returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values or the last available values via the gaps parameter.

If the gaps parameter uses [barmerge.gaps_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.gaps_on), the function returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) results on all chart bars where new data is not yet confirmed from the requested context. Otherwise, if the parameter uses [barmerge.gaps_off](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.gaps_off), the function fills the gaps in the requested data with the last confirmed values on historical bars and the most recent developing values on realtime bars.

## ​gaps​ (cont. 1)

The script below demonstrates the difference in behavior by plotting the results from two [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls that fetch the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price of the current symbol from the hourly timeframe on a 1-minute chart. The first call uses gaps = barmerge.gaps_off and the second uses gaps = barmerge.gaps_on:

```
//@version=6
indicator("`gaps` demo", overlay = true)

//@variable The `close` requested from the hourly timeframe without gaps.
float dataWithoutGaps = request.security(syminfo.tickerid, "60", close, gaps = barmerge.gaps_off)
//@variable The `close` requested from the hourly timeframe with gaps.
float dataWithGaps = request.security(syminfo.tickerid, "60", close, gaps = barmerge.gaps_on)

// Plot the requested data.
plot(dataWithoutGaps, "Data without gaps", color.blue, 3, plot.style_linebr)
plot(dataWithGaps, "Data with gaps", color.purple, 15, plot.style_linebr)

// Highlight the background for realtime bars.
bgcolor(barstate.isrealtime ? color.new(color.aqua, 70) : na, title = "Realtime bar highlight")
```
