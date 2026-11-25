---
title: "Limitations: Maximum bars forward"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/limitations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Limitations: Maximum bars forward."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-limitations-9.md
---

# Limitations

> Source: https://www.tradingview.com/pine-script-docs/writing/limitations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Limitations: Maximum bars forward.

## Maximum bars forward

When positioning drawings using [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_index), it is possible to use bar index values greater than that of the current bar as x coordinates. A maximum of 500 bars in the future can be referenced.

This example shows how we use the maxval parameter in our [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input%7Bdot%7Dint) function call to cap the user-defined number of bars forward we draw a projection line so that it never exceeds the limit:

```
//@version=6
indicator("Max bars forward example", overlay = true)

// This function draws a `line` using bar index x-coordinates.
drawLine(bar1, y1, bar2, y2) =>
    // Only execute this code on the last bar.
    if barstate.islast
        // Create the line only the first time this function is executed on the last bar.
        var line lin = line.new(bar1, y1, bar2, y2, xloc.bar_index)
        // Change the line's properties on all script executions on the last bar.
        line.set_xy1(lin, bar1, y1)
        line.set_xy2(lin, bar2, y2)

// Input determining how many bars forward we draw the `line`.
int forwardBarsInput = input.int(10, "Forward Bars to Display", minval = 1, maxval = 500)

// Calculate the line's left and right points.
int   leftBar  = bar_index[2]
float leftY    = high[2]
int   rightBar = leftBar + forwardBarsInput
float rightY   = leftY + (ta.change(high)[1] * forwardBarsInput)

// This function call is executed on all bars, but it only draws the `line` on the last bar.
drawLine(leftBar, leftY, rightBar, rightY)
```

## Chart bars

The number of bars appearing on charts is dependent on the amount of historical data available for the chart's symbol and timeframe, and on the type of account you hold. When the required historical date is available, the minimum number of chart bars is:
- 40000 historical bars for the Ultimate plan.
- 25000 historical bars for the Expert plan.
- 20000 historical bars for the Premium plan.
- 10000 historical bars for Essential and Plus plans.
- 5000 historical bars for other plans.

## Trade orders in backtesting

A script can place a maximum of 9000 orders when backtesting strategies. Once it reaches that limit, the earlier orders are trimmed to store the information of new orders. Programmers can use the [strategy.closedtrades.first_index](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.closedtrades.first_index) variable to reference the index of the earliest untrimmed trade.

When using Deep Backtesting, the order limit is 1,000,000.

[

Previous

#### Publishing scripts](/pine-script-docs/writing/publishing)

## On this page[

- Introduction](#introduction)[
- Time](#time)[
- Script compilation](#script-compilation)[
- Script execution](#script-execution)[
- Loop execution](#loop-execution)[
- Chart visuals](#chart-visuals)[
- Plot limits](#plot-limits)[
- Line, box, polyline, and label limits](#line-box-polyline-and-label-limits)[
- Table limits](#table-limits)[
- request.*() calls](#request-calls)[
- Number of calls](#number-of-calls)[
- Intrabars](#intrabars)[
- Tuple element limit](#tuple-element-limit)[
- Script size and memory](#script-size-and-memory)[
- Compiled tokens](#compiled-tokens)[
- Variables per scope](#variables-per-scope)[
- Compilation request size](#compilation-request-size)[
- Collections](#collections)[
- Other limitations](#other-limitations)[
- Maximum bars back](#maximum-bars-back)[
- Maximum bars forward](#maximum-bars-forward)[
- Chart bars](#chart-bars)[
- Trade orders in backtesting](#trade-orders-in-backtesting)
