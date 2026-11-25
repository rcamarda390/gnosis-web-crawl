---
title: "Fills: Box and polyline fills"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/fills
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Fills: Box and polyline fills."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-fills-4.md
---

# Fills

> Source: https://www.tradingview.com/pine-script-docs/visuals/fills · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Fills: Box and polyline fills.

## Box and polyline fills

The [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) and [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) types allow scripts to draw geometric shapes and other formations on the chart. Scripts create [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) and [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) with the [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) and [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) functions, which include parameters that allow the drawings to fill their visual spaces.

To fill the space inside the borders of a [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) with a specified color, include a bgcolor argument in the [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) function. To fill a polyline’s visual space, pass a fill_color argument to the [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) function.

For example, this script draws an octagon with a [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) and an inscribed rectangle with a [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) on the last confirmed historical bar. It determines the size of the drawings using the value from the radius variable, which corresponds to approximately one-fourth of the number of bars visible on the chart. We included fill_color = color.new(color.blue, 60) in the [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) call to fill the octagon with a translucent blue color, and we used bgcolor = color.purple in the [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) call to fill the inscribed rectangle with opaque purple:

## Box and polyline fills (cont. 1)

```
//@version=6
indicator("Box and polyline fills demo")

//@variable The number of visible chart bars, excluding the leftmost and rightmost bars.
var int barCount = 0
if time > chart.left_visible_bar_time and time < chart.right_visible_bar_time
    barCount += 1

//@variable The approximate radius used to calculate the octagon and rectangle coordinates.
int radius = math.ceil(barCount / 4)

if barstate.islastconfirmedhistory
    //@variable An array of chart points. The polyline uses all points in this array, but the box only needs two.
    array<chart.point> points = array.new<chart.point>()
    //@variable The counterclockwise angle of each point, in radians. Updates on each loop iteration.
    float angle = 0.0
    //@variable The radians to add to the `angle` on each loop iteration.
    float increment = 0.25 * math.pi
    // Loop 8 times to calculate octagonal points.
    for i = 0 to 7
        //@variable The point's x-coordinate (bar offset).
        int x = int(math.round(math.cos(angle) * radius))
        //@variable The point's y-coordinate.
        float y = math.round(math.sin(angle) * radius)
        // Push a new chart point into the `points` array and increase the `angle`.
        points.push(chart.point.from_index(bar_index - radius + x, y))
        angle += increment
    // Create a closed polyline to draw the octagon and fill it with translucent blue.
    polyline.new(points, closed = true, fill_color = color.new(color.blue, 60))
    // Create a box for the rectangle using index 3 and 7 for the top-left and bottom-right corners,
    // and fill it with opaque purple.
    box.new(points.get(3), points.get(7), bgcolor = color.purple)
```

See this manual’s [Lines and boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) page to learn more about working with these types.

 [

Previous

####   Colors  ](/pine-script-docs/visuals/colors) [

Next

####  Levels   ](/pine-script-docs/visuals/levels)

## On this page[

- Introduction](#introduction)[
- plot() and hline() fills](#plot-and-hline-fills)[
- Line fills](#line-fills)[
- Box and polyline fills](#box-and-polyline-fills)
