---
title: "Visuals: Drawing with lines"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Drawing with lines."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-17.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Drawing with lines.

## Drawing with lines

Lines are simpler than polylines. A [line](https://www.tradingview.com/pine-script-docs/concepts/lines-and-boxes/#lines) in Pine Script is straight connection between two points. Here’s how to use lines for drawing shapes:
- Determine the start and end points for each line, recognizing that every edge of your shape must be delineated separately.
- For each side of the shape, input the precise starting and ending coordinates to create individual line segments.
- Ensure that the end of one line meets the start of the next, to form a closed shape.

An advantage of using separate lines is that scripts can customize the style of each line separately. Additionally, arrays are optional for line management – as opposed to mandatory for polylines – which can result in simpler code in some cases. For large, complex shapes, however, polylines are more convenient.

The following example script creates six sets of interactive points by pairing price and time inputs, using the same inline arguments. When the script is added to the chart, it prompts the user to click six points on the chart (because the inputs use confirm = true). The script joins the points and creates two triangles.

## Drawing with lines (cont. 1)

```
//@version=6
indicator("Triangles", "", true)

// Create interactive point inputs using pairs of inputs with the same `inline` argument, and the `confirm` parameter.
string GRP1     = "Triangle A"
int    x1AInput = input.time( 0, "Point 1", inline = "A1", group = GRP1, confirm = true)
float  y1AInput = input.price(0, "",        inline = "A1", group = GRP1, confirm = true)

int    x2AInput = input.time( 0, "Point 2", inline = "A2", group = GRP1, confirm = true)
float  y2AInput = input.price(0, "",        inline = "A2", group = GRP1, confirm = true)

int    x3AInput = input.time( 0, "Point 3", inline = "A3", group = GRP1, confirm = true)
float  y3AInput = input.price(0, "",        inline = "A3", group = GRP1, confirm = true)

string GRP2     = "Triangle B"
int    x1BInput = input.time( 0, "Point 1", inline = "B1", group = GRP2, confirm = true)
float  y1BInput = input.price(0, "",        inline = "B1", group = GRP2, confirm = true)

int    x2BInput = input.time( 0, "Point 2", inline = "B2", group = GRP2, confirm = true)
float  y2BInput = input.price(0, "",        inline = "B2", group = GRP2, confirm = true)

int    x3BInput = input.time( 0, "Point 3", inline = "B3", group = GRP2, confirm = true)
float  y3BInput = input.price(0, "",        inline = "B3", group = GRP2, confirm = true)

// @function         Constructs a triangle on the chart using three vertices and a specified line color.
// @param vx1        (int)    The bar time of the first vertex.
// @param vy1        (float)  The price of the first vertex.
// @param vx2        (int)    The bar time of the second vertex.
// @param vy2        (float)  The price of the second vertex.
// @param vx3        (int)    The bar time of the third vertex.
// @param vy3        (float)  The price of the third vertex.
// @param lineColor  (color)  The color of the triangle's edges.
// @param labelName  (string) The text to display in the label at the triangle's peak.
// @returns          (label)  The label to plot the text for the triangle.
drawTriangle(int vx1, float vy1, int vx2, float vy2, int vx3, float vy3, color lineColor, string name) =>
    line.new(vx1, vy1, vx2, vy2, xloc = xloc.bar_time, color = lineColor)
    line.new(vx2, vy2, vx3, vy3, xloc = xloc.bar_time, color = lineColor)
    line.new(vx1, vy1, vx3, vy3, xloc = xloc.bar_time, color = lineColor)
    array<int>   xValues = array.from(vx1, vx2, vx3)
    array<float> yValues = array.from(vy1, vy2, vy3)
    float yMax = array.max(yValues)
    int   xMax = array.get(xValues, array.indexof(yValues, yMax))
    label.new(xMax, yMax, name, xloc = xloc.bar_time, color = color(na), textcolor = color.gray)

// We draw the shapes only once for efficiency.
if barstate.isfirst
    drawTriangle(x1AInput, y1AInput, x2AInput, y2AInput, x3AInput, y3AInput, color.lime,    "A")
    drawTriangle(x1BInput, y1BInput, x2BInput, y2BInput, x3BInput, y3BInput, color.fuchsia, "B")
```
