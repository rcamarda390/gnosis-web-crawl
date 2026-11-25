---
title: "Lines and boxes: Reading line values"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Reading line values."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-9.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Reading line values.

## Reading line values

The line.* namespace includes getter functions, which allow a script to retrieve values from a [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) object for further use:
- [line.get_x1()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_x1) and [line.get_x2()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_x2) respectively get the first and second x-coordinate from the id line. Whether the value returned represents a bar index or time value depends on the line's xloc property.
- [line.get_y1()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_y1) and [line.get_y2()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_y2) respectively get the id line's first and second y-coordinate.
- [line.get_price()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_price) retrieves the price (y-coordinate) from a line id at a specified x value, including at bar indices outside the line's start and end points. This function is only compatible with lines that use [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index) as the xloc value.

The script below draws a new line upon the onset of a rising or falling price pattern forming over length bars. It uses the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to declare the directionLine variable on the first chart bar. The line reference assigned to directionLine persists over subsequent bars until the newDirection condition occurs, in which case the script assigns a creates a new line with [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new) and assigns that line’s reference to the variable.

## Reading line values (cont. 1)

On every bar, the script calls the [line.get_y2()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_y2), [line.get_y1()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_y1), [line.get_x2()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_x2), and [line.get_x1()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_x1) getters as [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) to retrieve values from the current line referenced by directionLine and calculate its slope, then uses the result to determine the color of each drawing and plot. The script retrieves an extended value of the current line from beyond its second point using [line.get_price()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.get_price) and [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the returned value on the chart:
