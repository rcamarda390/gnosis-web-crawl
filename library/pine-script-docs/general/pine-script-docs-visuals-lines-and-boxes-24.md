---
title: "Lines and boxes: Creating polylines (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Creating polylines (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-25.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Creating polylines (cont. 1).

## Creating polylines (cont. 1)

Specifies which field from each [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) in the points array the polyline uses for its x-coordinates. When its value is [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index), the function uses the index fields to create the polyline. When its value is [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time), the function uses the time fields. The default value is [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index).

line_color

Specifies the color of all line segments in the polyline drawing. The default is color.blue.

fill_color

Controls the color of the closed space filled by the polyline drawing. Its default value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

line_style

Specifies the style of the polyline, which can be any of the available options in the [Line styles](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) section of this page. The default is [line.style_solid](https://www.tradingview.com/pine-script-reference/v6/#var_line.style_solid).

line_width

Specifies the width of the polyline, in pixels. The default value is 1.

force_overlay

If true, the drawing will display on the main chart pane, even when the script occupies a separate pane. Optional. The default is false.

This script demonstrates a simple example of drawing a polyline on the chart. It uses [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) to push the reference of a new [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) object with an alternating price value into a points array and colors the background with [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) once every length bars.

## Creating polylines (cont. 2)

On the last confirmed historical bar, where [barstate.islastconfirmedhistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islastconfirmedhistory) is true, the script creates a new polyline with [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new). The polyline drawing passes through the coordinates of each [chart point](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in the points array in order, starting from the first point:

```
//@version=6
indicator("Creating polylines demo", "Oscillating polyline")

//@variable The number of bars between each point in the drawing.
int length = input.int(20, "Length between points", 2)

//@variable An array of `chart.point` objects to sequentially connect with a polyline.
var points = array.new<chart.point>()

//@variable The y-coordinate of each point in the `points`. Alternates between 1 and -1 on each `newPoint`.
var int yValue = 1

//@variable Is `true` once every `length` bars, `false` otherwise.
bool newPoint = bar_index % length == 0

if newPoint
    // Push a new `chart.point` into the `points`. The new point contains `time` and `index` info.
    points.push(chart.point.now(yValue))
    // Change the sign of the `yValue`.
    yValue *= -1

// Draw a new `polyline` on the last confirmed historical chart bar.
// The polyline uses the `time` field from each `chart.point` in the `points` array as x-coordinates.
if barstate.islastconfirmedhistory
    polyline.new(points, xloc = xloc.bar_time, line_color = #9151A6, line_width = 3)

// Highlight the chart background on every `newPoint` condition.
bgcolor(newPoint ? color.new(color.gray, 70) : na, title = "New point highlight")
```
