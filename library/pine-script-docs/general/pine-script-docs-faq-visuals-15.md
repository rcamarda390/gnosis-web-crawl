---
title: "Visuals: Drawing with polylines"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Drawing with polylines."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-16.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Drawing with polylines.

## Drawing with polylines

Polylines offer an efficient method for constructing complex shapes on a chart. To draw a shape with polylines, follow these steps:
1. Create an array containing objects of type [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) that define the vertices of your desired shape.
1. Pass this array to the [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) function. This function draws sequential lines between the points in the order they appear in the array.
1. Choose between straight or curved lines, enabling the creation of a diverse range of shapes.

This method is particularly useful for joining many points with a single object. A single polyline object can join up to 10,000 points, and one script can contain up to 100 polyline objects.

The following example script creates five sets of interactive points by placing price and time inputs inline. When the user adds the script to the chart, the script prompts them to place five points on the chart. The script adds the points to an array and passes the array to the [polyline.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_polyline.new) function, which connects the points with lines, constructing a shape.

## Drawing with polylines (cont. 1)

```
//@version=6
indicator("Polylines example", overlay = true)

//@variable If `true`, the connections in the polyline are curved lines.
bool curvedInput = input.bool(false, "Curve Polyline")
//@variable If `true`, connects the first point in the polyline to the last point.
bool closedInput = input.bool(true,  "Close Polyline")
//@variable The color of the space filled by the polyline.
color fillcolor = input.color(color.new(color.blue, 90), "Fill Color")

// Time and price input pairs for the polyline's points.
int    p1x = input.time( 0, "p1", confirm = true, inline = "p1")
float  p1y = input.price(0, "  ", confirm = true, inline = "p1")
int    p2x = input.time( 0, "p2", confirm = true, inline = "p2")
float  p2y = input.price(0, "  ", confirm = true, inline = "p2")
int    p3x = input.time( 0, "p3", confirm = true, inline = "p3")
float  p3y = input.price(0, "  ", confirm = true, inline = "p3")
int    p4x = input.time( 0, "p4", confirm = true, inline = "p4")
float  p4y = input.price(0, "  ", confirm = true, inline = "p4")
int    p5x = input.time( 0, "p5", confirm = true, inline = "p5")
float  p5y = input.price(0, "  ", confirm = true, inline = "p5")

if barstate.islastconfirmedhistory
    //@variable An array of `chart.point` objects for the new polyline.
    var array<chart.point> points = array.new<chart.point>()
    // Push new `chart.point` instances into the `points` array.
    points.push(chart.point.from_time(p1x, p1y))
    points.push(chart.point.from_time(p2x, p2y))
    points.push(chart.point.from_time(p3x, p3y))
    points.push(chart.point.from_time(p4x, p4y))
    points.push(chart.point.from_time(p5x, p5y))
    // Add labels for each `chart.point` in `points`.
    label l1p1 = label.new(points.get(0), "p1", xloc.bar_time, color = na)
    label l1p2 = label.new(points.get(1), "p2", xloc.bar_time, color = na)
    label l2p1 = label.new(points.get(2), "p3", xloc.bar_time, color = na)
    label l2p2 = label.new(points.get(3), "p4", xloc.bar_time, color = na)
    label l3p1 = label.new(points.get(4), "p5", xloc.bar_time, color = na)
    // Create a new polyline that connects each `chart.point` in the `points` array, starting from the first.
    polyline.new(points, curvedInput, closedInput, xloc.bar_time, fill_color = fillcolor)
```

## Drawing with polylines (cont. 2)

Note that:
- The five sets of time and price inputs are paired to form interactive points because they share matching inline arguments.
