---
title: "Lines and boxes: Modifying lines (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Modifying lines (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-8.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Modifying lines (cont. 3).

## Modifying lines (cont. 3)

```
//@version=6
indicator("Modifying lines demo", overlay = true)

//@variable The size of each period.
string timeframe = input.timeframe("D", "Timeframe")

//@variable A line connecting the period's opening and closing prices.
var line periodLine = na

//@variable The first point of the line. Contains `time` and `index` information.
var chart.point openPoint = chart.point.now(open)
//@variable The closing point of the line. Contains `time` and `index` information.
var chart.point closePoint = chart.point.now(close)

if timeframe.change(timeframe)
    //@variable The final color of the `periodLine`.
    color finalColor = switch
        closePoint.price > openPoint.price => color.green
        closePoint.price < openPoint.price => color.red
        =>                                    color.gray

    // Update the color of the current `periodLine` to the `finalColor`.
    line.set_color(periodLine, finalColor)

    // Assign new points to the `openPoint` and `closePoint`.
    openPoint  := chart.point.now(open)
    closePoint := chart.point.now(close)
    // Assign a new line to the `periodLine`. Uses `time` fields from the `openPoint` and `closePoint` as x-coordinates.
    periodLine := line.new(openPoint, closePoint, xloc.bar_time, style = line.style_arrow_right, width = 3)

else if not na(periodLine)
    // Assign a new point to the `closePoint`.
    closePoint := chart.point.now(close)

    //@variable The color of the developing `periodLine`.
    color developingColor = switch
        closePoint.price > openPoint.price => color.aqua
        closePoint.price < openPoint.price => color.fuchsia
        =>                                    color.gray

    // Update the coordinates of the line's second point using the new `closePoint`.
    // It uses the `time` field from the point for its new x-coordinate.
    periodLine.set_second_point(closePoint)
    // Update the color of the line using the `developingColor`.
    periodLine.set_color(developingColor)
```

## Modifying lines (cont. 4)

Note that:
- Each line drawing in this example uses the [line.style_arrow_right](https://www.tradingview.com/pine-script-reference/v6/#var_line.style_arrow_right) style. See the [Line styles](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) section below for an overview of all available style settings.

## Line styles

Users can control the style of their scripts' line drawings by passing one of the following variables as the style argument in their [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new) or [line.set_style()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_style) function calls:

|  Argument |  Line |
|  line.style_solid |   |
|  line.style_dotted |   |
|  line.style_dashed |   |
|  line.style_arrow_left |   |
|  line.style_arrow_right |   |
|  line.style_arrow_both |   |

Note that:
- Polylines can also use any of these variables as their line_style value. See the [Creating polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) section of this page.
