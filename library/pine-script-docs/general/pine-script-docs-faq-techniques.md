---
title: "Techniques"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-2.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques.

## How can I prevent the “Bar index value of the ​x​ argument is too far from the current bar index. Try using ​time​ instead” and “Objects positioned using xloc.bar_index cannot be drawn further than X bars into the future” errors?

Both these errors occur when creating objects too distant from the current bar. An x point on a [line](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), or [box](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) can not be more than 9999 bars in the past or more than 500 bars in the future relative to the bar on which the script draws it.

Scripts can draw objects beyond these limits, however, using [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time) instead of the xloc parameter, and [time](https://www.tradingview.com/pine-script-reference/v6/#fun_time) as an alternative to [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) for the x arguments.

Note that, by default, all drawings use xloc.bar_index, which means that the values passed to their x-coordinates are treated as if they are bar indices. If drawings use a time-based value without specifying xloc = xloc.bar_time, the timestamp – which is usually an int value of trillions of milliseconds – is treated as an index of a bar in the future, and inevitably exceeds the 500 future bars limit. To use time-based values for drawings, always specify xloc.bar_time.

## How can I update the right side of all lines or boxes?

Scripts can update the x2 value of all lines or boxes by storing them in an array and using a [for…in](https://www.tradingview.com/pine-script-reference/v6/#op_for...in) loop to iterate over each object. Update the x2 value using the [line.set_x2()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_x2) or [box.set_right()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_right) functions.

In the example below, we create a custom array and go over it to extend lines with each new bar:

```
//@version=6
indicator("Update x2 demo", "", true)

int activeLevelsInput = input.int(10, "Number of levels")
int pivotLegsInput    = input.int(5,  "Pivot length")

// Save pivot prices.
float pHi = ta.pivothigh(pivotLegsInput, pivotLegsInput)
// Initialize an array for lines on the first bar, sized to match the number of levels to track.
var array<line> pivotLines = array.new<line>(activeLevelsInput)

// Check for a pivot. Add a new line to the array. Remove and delete the oldest line.
if not na(pHi)
    line newPivotLine = line.new(bar_index[pivotLegsInput], pHi, bar_index, pHi)
    pivotLines.push(newPivotLine)
    pivotLines.shift().delete()

// Update all line x2 values.
if barstate.islast
    for eachLine in pivotLines
        eachLine.set_x2(bar_index)
```

As an alternative to adding new drawings to a custom array, scripts can use the appropriate built-in variable that collects all instances of a drawing type. These arrays use the <drawingNamespace>.all naming scheme: for example, scritps can access all drawn labels by referring to [label.all](https://www.tradingview.com/pine-script-reference/v6/#var_label.all), all polylines with [polyline.all](https://www.tradingview.com/pine-script-reference/v6/#var_polyline.all), etc. Scripts can iterate over these arrays in the same way as with custom arrays.
