---
title: "Lines and boxes: Modifying lines"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Modifying lines."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-7.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Modifying lines.

## Modifying lines

The line.* namespace contains multiple setter functions that modify the properties of [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) instances:
- [line.set_first_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_first_point) and [line.set_second_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_second_point) respectively update the start and end points of the id line using information from the specified point.
- [line.set_x1()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_x1) and [line.set_x2()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_x2) set one of the x-coordinates of the id line to a new x value, which can represent a bar index or time value depending on the line's xloc property.
- [line.set_y1()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_y1) and [line.set_y2()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_y2) set one of the y-coordinates of the id line to a new y value.
- [line.set_xy1()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_xy1) and [line.set_xy2()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_xy2) update one of the id line's points with new x and y values.
- [line.set_xloc()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_xloc) sets the xloc of the id line and updates both of its x-coordinates with new x1 and x2 values.
- [line.set_extend()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_extend) sets the extend property of the id line.
- [line.set_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_color) updates the id line's color value.
- [line.set_style()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_style) changes the style of the id line.

## Modifying lines (cont. 1)

- [line.set_width()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_width) sets the width of the id line.

All setter functions directly modify the id line passed into the call and do not return any value. Each setter function accepts “series” arguments, as a script can change a line's properties throughout its execution.

The following example draws lines connecting the opening price of a timeframe to its closing price. The script uses the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to declare periodLine and the variables that reference [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) objects (openPoint and closePoint) only on the first chart bar, and it assigns new references to these variables over its execution. After detecting a new bar on the specified timeframe with [timeframe.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.change), the script uses [line.set_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_color) to set the color property of the current line referenced by periodLine, creates new chart points for openPoint and closePoint using [chart.point.now()](https://www.tradingview.com/pine-script-reference/v6/#fun_chart.point.now), calls [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new) to create another line anchored to those points, then assigns the new line’s reference to periodLine.

## Modifying lines (cont. 2)

On other bars where the periodLine reference is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), the script assigns a new [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) reference to the closePoint variable, then uses [line.set_second_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_second_point) and [line.set_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_color) as [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) to update the end coordinate and color of the latest line:
