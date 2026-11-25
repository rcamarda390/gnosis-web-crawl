---
title: "Lines and boxes: Reading line values (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Reading line values (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-10.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Reading line values (cont. 2).

## Reading line values (cont. 2)

```
//@version=6
indicator("Reading line values demo", overlay = true)

//@variable The number of bars for rising and falling calculations.
int length = input.int(2, "Length", 2)

//@variable A line that's drawn whenever `hlc3` starts rising or falling over `length` bars.
var line directionLine = na

//@variable Is `true` when `hlc3` is rising over `length` bars, `false` otherwise.
bool rising = ta.rising(hlc3, length)
//@variable Is `true` when `hlc3` is falling over `length` bars, `false` otherwise.
bool falling = ta.falling(hlc3, length)
//@variable Is `true` when a rising or falling pattern begins, `false` otherwise.
bool newDirection = (rising and not rising[1]) or (falling and not falling[1])

// Update the `directionLine` when `newDirection` is `true`. The line uses the default `xloc.bar_index`.
if newDirection
    directionLine := line.new(bar_index - length, hlc3[length], bar_index, hlc3, width = 3)

//@variable The slope of the `directionLine`.
float slope = (directionLine.get_y2() - directionLine.get_y1()) / (directionLine.get_x2() - directionLine.get_x1())
//@variable The value extrapolated from the `directionLine` at the `bar_index`.
float lineValue = line.get_price(directionLine, bar_index)

//@variable Is `color.green` when the `slope` is positive, `color.red` otherwise.
color slopeColor = slope > 0 ? color.green : color.red

// Update the color of the `directionLine`.
directionLine.set_color(slopeColor)
// Plot the `lineValue`.
plot(lineValue, "Extrapolated value", slopeColor, 3, plot.style_circles)
```

## Reading line values (cont. 3)

Note that:
- This example calls the second overload of the [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new) function, which uses x1, y1, x2, and y2 parameters to define the start and end points of the line. The x1 value is length bars behind the current [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index), and the y1 value is the [hlc3](https://www.tradingview.com/pine-script-reference/v6/#var_hlc3) value at that index. The x2 and y2 in the function call use the current bar's [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) and [hlc3](https://www.tradingview.com/pine-script-reference/v6/#var_hlc3) values.
- The [line.get_price()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_price) function call treats the directionLine as though it extends infinitely, regardless of its extend property.
- The script only displays approximately the last 50 lines on the chart, but the [plot](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) of extrapolated values spans throughout the chart's history.
