---
title: "Visuals: Plotting trend lines (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Plotting trend lines (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-8.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Plotting trend lines (cont. 1).

## Plotting trend lines (cont. 1)

```
//@version=6
indicator("Simple trend lines demo", overlay = true, max_lines_count = 500)

int   pivotSizeInput    = input.int(20,                "Pivot lookback/look forward", minval = 1, maxval = 50)
int   maxLinesInput     = input.int(2,                 "Quantity of lines to track per pivot", minval = 0, maxval = 50)
color loTrendColorInput = input.color(color.lime,    "Low pivot")
color hiTrendColorInput = input.color(color.fuchsia, "High pivot")

// @function            Draws a line from the previous pivot when a new pivot of the same type occurs.
//                      Keeps the number of lines under a specified number by deleting excess lines.
// @param lineArray     (array<line>) An array to store and manage the line objects.
// @param pivotValue    (float) The pivot price when a pivot is found.
// @param pivotSize     (simple int) The size of the pivot lookback/look forward.
// @param maxLinesCount (simple int) The maximum number of lines to keep.
// @param lineColor     (color) The color for the line.
// @returns             (void) The function has no explicit return.
queueLine(array<line> lineArray, float pivotValue, simple int pivotSize, simple int maxLinesCount, color lineColor) =>
    var array<chart.point> pointArray = array.new<chart.point>(2, chart.point.new(na, na, na))
    if not na(pivotValue)
        pointArray.push(chart.point.from_index(bar_index - pivotSize, pivotValue))
        if pointArray.size() > 2
            pointArray.shift()
        chart.point firstPoint  = pointArray.first()
        chart.point secondPoint = pointArray.last()
        line ln = line.new(firstPoint, secondPoint, extend = extend.right, color = lineColor, style = line.style_dotted)
        lineArray.push(ln)
        if lineArray.size() > maxLinesCount
            line.delete(lineArray.shift())

// Initialize two empty arrays for the high and low trend lines on the first bar.
var array<line> hiLinesArray = array.new<line>()
var array<line> loLinesArray = array.new<line>()

// Detect new pivots.
float hiPivot = ta.pivothigh(pivotSizeInput, pivotSizeInput)
float loPivot = ta.pivotlow(pivotSizeInput,  pivotSizeInput)

// Draw new lines between the two most recent pivots when a pivot occurs, and add them to the line array.
// The number of lines is limited to the specified number, after which lines are removed from the array *and* deleted.
queueLine(hiLinesArray, hiPivot, pivotSizeInput, maxLinesInput, hiTrendColorInput)
queueLine(loLinesArray, loPivot, pivotSizeInput, maxLinesInput, loTrendColorInput)

// Visually highlight the pivot points with a dot.
plot(hiPivot, "Pivot High", hiTrendColorInput, 3, plot.style_circles, offset = -pivotSizeInput)
plot(loPivot, "Pivot Low",  loTrendColorInput, 3, plot.style_circles, offset = -pivotSizeInput)
```

## Plotting trend lines (cont. 2)

Note that:
- For simplicity, we do not deactivate lines when price crosses them. For an example of how to do this, see the example script from the previous section, [Plotting support and resistance](by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md).
- We store the lines in arrays, which makes it easier to manage them. In this script, unlike in the example script in the previous section, we delete the line object at the same time as we remove it from the array.
