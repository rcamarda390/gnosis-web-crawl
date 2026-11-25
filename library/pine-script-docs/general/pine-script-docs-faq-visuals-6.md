---
title: "Visuals: Plotting support and resistance (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Plotting support and resistance (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-7.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Plotting support and resistance (cont. 1).

## Plotting support and resistance (cont. 1)

```
//@version=6
indicator("Support and resistance demo", "", true, max_lines_count = 500)

color hiPivotColorInput  = input.color(color.fuchsia, "High pivot color")
color loPivotColorInput  = input.color(color.lime,    "Low pivot color")
int   pivotSizeInput     = input.int(5,                 "Pivot lookback/look forward")
int   maxLineLengthInput = input.int(100,               "Maximum line length",  minval = 2)

// @function        Extends every line in `lineArray` until price crosses it or it exceeds `maxLength` in length.
// @param lineArray (array<line>) An array storing the lines to check.
// @param maxLength (int) The maximum length a line can have.
// @returns         (void) The function has no explicit return.
checkLinesForBreaches(array<line> lineArray, int maxLength) =>
    // If there are no lines, the `from` value is `na` and we do not loop.
    int fromValue = lineArray.size() > 0 ? lineArray.size() - 1 : na
    // We loop the array in reverse to avoid errors even when we remove the first element in the array.
    for i = fromValue to 0
        // Check each line crosses and length.
        line  eachLine       = lineArray.get(i)
        float linePrice      = eachLine.get_price(bar_index)
        bool  lineWasCrossed = math.sign(close[1] - linePrice) != math.sign(close - linePrice)
        bool  lineIsTooLong  = bar_index - eachLine.get_x1() > maxLength
        // Set the rightmost point of each line to the current bar.
        eachLine.set_x2(bar_index)
        // Set lines inactive if they have been crossed or are too long.
        if lineWasCrossed or lineIsTooLong
            // Stop the line from extending to the right.
            eachLine.set_extend(extend.none)
            // Remove the line from the array. The line stays on the chart but does not extend on further bars.
            lineArray.remove(i)

// Arrays of active lines.
var array<line> hiPivotLines = array.new<line>()
var array<line> loPivotLines = array.new<line>()

// Detect new pivots and record their values.
float hiPivot = ta.pivothigh(pivotSizeInput, pivotSizeInput)
float loPivot = ta.pivotlow(pivotSizeInput,  pivotSizeInput)

// Create new lines on new pivots and add to arrays.
x1 = bar_index - pivotSizeInput
if not na(hiPivot)
    hiPivotLines.push(line.new(x1, hiPivot, bar_index, hiPivot, extend = extend.right, color = hiPivotColorInput))
if not na(loPivot)
    loPivotLines.push(line.new(x1, loPivot, bar_index, loPivot, extend = extend.right, color = loPivotColorInput))

// Extend lines if they are still active.
checkLinesForBreaches(hiPivotLines, maxLineLengthInput)
checkLinesForBreaches(loPivotLines, maxLineLengthInput)
```

## Plotting support and resistance (cont. 2)

Note that:
- When price crosses a line, it becomes inactive. The script no longer updates inactive lines and does not extend them to the right.
- We store lines in one of two arrays, and remove lines from their array if they become inactive. Removing an object from an array does not delete the object.

## Plotting trend lines

The following example script uses the ta.pivot*() built-in functions to detect pivot highs and lows, and then draws lines that connect the two most recent pivots of the same type. The lines extend indefinitely to the right. If the script draws a new line that causes the total number of lines to exceed a specified maximum number, it deletes the oldest line:
