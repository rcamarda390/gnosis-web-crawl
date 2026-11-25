---
title: "Lines and boxes: Creating polylines (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Creating polylines (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-27.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Creating polylines (cont. 5).

## Creating polylines (cont. 5)

To visualize the behavior, this script also creates a horizontal [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) at the price value from each [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) instance in the points array, and it displays another polyline connecting the same points with straight line segments. As we see on the chart, both polylines pass through all coordinates from the points array. However, the curvy polyline occasionally reaches beyond the vertical boundaries indicated by the horizontal [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), whereas the polyline drawn using straight segments does not:

## Creating polylines (cont. 6)

```
//@version=6
indicator("Curved drawings demo", "Random oscillating polylines")

//@variable The number of bars between each point in the drawing.
int length = input.int(20, "Length between points", 2)

//@variable An array of `chart.point` objects to sequentially connect with a polyline.
var points = array.new<chart.point>()

//@variable The sign of each `price` in the `points`. Alternates between 1 and -1 on each `newPoint`.
var int yValue = 1

//@variable Is `true` once every `length` bars.
bool newPoint = bar_index % length == 0

if newPoint
    // Push a new `chart.point` with a randomized `price` into the `points`.
    // The new point contains `time` and `index` info.
    points.push(chart.point.now(yValue * math.random()))
    // Change the sign of the `yValue`.
    yValue *= -1

    //@variable The newest `chart.point`.
    lastPoint = points.last()
    // Draw a horizontal line at the `lastPoint.price`. This line uses the default `xloc.bar_index`.
    line.new(lastPoint.index - length, lastPoint.price, lastPoint.index + length, lastPoint.price, color = color.red)

// Draw two `polyline` instances on the last confirmed chart bar.
// Both polylines use the `time` field from each `chart.point` in the `points` array as x-coordinates.
if barstate.islastconfirmedhistory
    polyline.new(points, curved = false, xloc = xloc.bar_time, line_color = #EB8A3B, line_width = 2)
    polyline.new(points, curved = true, xloc = xloc.bar_time, line_color = #9151A6, line_width = 3)

// Highlight the chart background on every `newPoint` condition.
bgcolor(newPoint ? color.new(color.gray, 70) : na, title = "New point highlight")
```

#### Closed shapes

## Creating polylines (cont. 7)

Since a single polyline can contain numerous straight or curved line segments, and the closed parameter allows the drawing to connect the coordinates from the first and last [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) in its [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of points, programmers can use polylines to draw many different types of closed polygonal shapes.

Let's draw some polygons in Pine. The following script periodically draws randomized polygons centered at [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2) price values.

On each occurrence of the newPolygon condition, the script clears the points array with [array.clear()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.clear), calculates numberOfSides and rotationOffset values based on values from [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) calls, then uses a [for loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) to push numberOfSides new [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) into the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array). The chart points contain stepped coordinates from an elliptical path with xScale and yScale semi-axes. The script draws the polygon by connecting each point from the points array using a closed polyline with straight line segments:
