---
title: "Lines and boxes: Creating polylines (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Creating polylines (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-26.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Creating polylines (cont. 3).

## Creating polylines (cont. 3)

Note that:
- This script uses only one polyline to connect each [chart point](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) from the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) with straight line segments, and this drawing spans throughout the available chart data, starting from the first bar.
- While one can achieve a similar effect using [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), doing so would require a new [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) instance on each occurrence of the newPoint condition, and such a drawing would be limited to a maximum of 500 line segments. This single unclosed polyline drawing, on the other hand, can contain up to 9,999 line segments.

#### Curved drawings

Polylines can draw curves that are otherwise impossible to produce with [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) or [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md). When enabling the curved parameter of the [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) function, the resulting polyline interpolates nonlinear values between the coordinates from each [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) in its [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of points to generate a curvy effect.

For instance, the “Oscillating polyline” script in our previous example uses straight line segments to produce a drawing resembling a triangle wave, meaning a waveform that zig-zags between its peaks and valleys. If we set the curved parameter in the [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) call from that example to true, the resulting drawing would connect the points using curved segments, producing a smooth, nonlinear shape similar to a sine wave:

## Creating polylines (cont. 4)

```
//@version=6
indicator("Curved drawings demo", "Smooth oscillating polyline")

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

// Draw a new curved `polyline` on the last confirmed historical chart bar.
// The polyline uses the `time` field from each `chart.point` in the `points` array as x-coordinates.
if barstate.islastconfirmedhistory
    polyline.new(points, curved = true, xloc = xloc.bar_time, line_color = #9151A6, line_width = 3)

// Highlight the chart background on every `newPoint` condition.
bgcolor(newPoint ? color.new(color.gray, 70) : na, title = "New point highlight")
```

Notice that in this example, the smooth curves have relatively consistent behavior, and no portion of the drawing extends past its defined coordinates, which is not always the case when drawing curved polylines. The data used to construct a polyline heavily impacts the smooth, piecewise function it interpolates between its points. In some cases, the interpolated curve can reach beyond its actual coordinates.

Let's add some variation to the [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in our example's points array to demonstrate this behavior. In the version below, the script multiplies yValue by a pseudorandom value in each [chart.point.now()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.now) call.
