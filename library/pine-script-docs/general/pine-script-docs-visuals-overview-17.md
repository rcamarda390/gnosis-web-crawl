---
title: "Overview: Lines and polylines (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Lines and polylines (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-18.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Lines and polylines (cont. 3).

## Lines and polylines (cont. 3)

```
//@version=6
indicator("Polyline drawing demo", overlay = true)

//@variable The left and right strength of the pivot.
int pivotLegsInput = input.int(5, "Pivot leg length", minval = 1)
//@variable Switches the `polyline` drawing to a straight or curved line drawing.
bool isCurvedPolyline = input.bool(false, "Use curved polyline")

//@variable A persistent array that stores high and low pivots for the polyline.
var array<chart.point> pointsArray = array.new<chart.point>()
// Calculate the high and low pivot prices using `ta.pivot*()` functions.
float pivotHigh = ta.pivothigh(pivotLegsInput, pivotLegsInput)
float pivotLow = ta.pivotlow(pivotLegsInput, pivotLegsInput)
// Add all high and low pivot points sequentially to `pointsArray`, and draw labels at pivots to show prices.
if not na(pivotHigh)
    chart.point highPoint = chart.point.from_index(bar_index - pivotLegsInput, pivotHigh)
    pointsArray.push(highPoint)
    label.new(highPoint, "Pivot: " + str.tostring(pivotHigh, "##.##"))
if not na(pivotLow)
    chart.point lowPoint = chart.point.from_index(bar_index - pivotLegsInput, pivotLow)
    pointsArray.push(lowPoint)
    label.new(lowPoint, "Pivot: " + str.tostring(pivotLow, "##.##"), style = label.style_label_up)

// On the last confirmed bar, draw a polyline across the chart to connect all pivots in `pointsArray`.
if barstate.islastconfirmedhistory
    // First, remove chart points that are too far from the current bar, to prevent errors.
    // Iterate backwards to avoid index shifting issues when removing items.
    for i = (pointsArray.size() - 1) to 0
        chart.point point = pointsArray.get(i)
        if (bar_index - point.index) > 9999
            pointsArray.remove(i)

    polyline.new(pointsArray, curved = isCurvedPolyline, line_color = color.purple, line_width = 4)
    // For reference, display the total number of polyline drawings created by the script in a table cell on the chart.
    table displayTable = table.new(position.bottom_right, 1, 1, color.purple)
    displayTable.cell(0, 0, "Total polyline drawings: " + str.tostring(array.size(polyline.all)),
         text_color = color.white, text_size = size.large)
```

## Lines and polylines (cont. 4)

Note that:
- To avoid [runtime errors](by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md) due to the polyline trying to draw points more than approximately 9999 bars back from the current bar, one alternative is to use [chart.point.from_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.from_time) to set x-coordinates with [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). Here, we instead use a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) to remove [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) objects that are too far from the current bar, before drawing the polyline. Note that to accurately remove more than one element from an array using a loop, scripts must iterate backwards through the array.
- A polyline’s curved parameter accepts a “series” argument, so scripts can use [Boolean inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) like isCurvedPolyline in our example to easily switch between straight or curved line drawings from an indicator’s settings.

Scripts can fill the closed space of a polyline drawing using the [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) function’s fill_color parameter. To fill the space between two [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) with a specified color, use linefill objects, which are described in the next section.
