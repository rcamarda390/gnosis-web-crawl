---
title: "Lines and boxes: Creating lines"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Creating lines."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-4.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Creating lines.

## Creating lines

The [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new) function creates a new [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) instance to display on the chart. It has the following signatures:

```

line.new(first_point, second_point, xloc, extend, color, style, width, force_overlay) → series line

line.new(x1, y1, x2, y2, xloc, extend, color, style, width, force_overlay) → series line
```

The first overload of this function contains the first_point and second_point parameters. The first_point is a [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) representing the start of the line, and the second_point is a [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) representing the line's end. The function copies the information from these [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to determine the line's coordinates. Whether it uses the index or time fields from the first_point and second_point as x-coordinates depends on the function's xloc value.

The second overload specifies x1, y1, x2, and y2 values independently, where x1 and x2 are [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) values representing the starting and ending x-coordinates of the line, and y1 and y2 are [float](https://www.tradingview.com/pine-script-reference/v6/#type_float) values representing the y-coordinates. Whether the line considers the x values as bar indices or timestamps depends on the xloc value in the function call.

Both overloads share the same additional parameters:

xloc

Controls whether the x-coordinates of the new line use bar index or time values. Its default value is [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index).

## Creating lines (cont. 1)

When calling the first overload, using an xloc value of [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index) tells the function to use the index fields of the first_point and second_point, and a value of [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time) tells the function to use the time fields of the points.

When calling the second overload, an xloc value of [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index) prompts the function to treat the x1 and x2 arguments as bar index values. When using [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time), the function will treat x1 and x2 as time values.

When the specified x-coordinates represent bar index values, it's important to note that the minimum x-coordinate allowed is bar_index - 10000. For larger offsets, one can use [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time).

extend

Determines whether the drawn line will infinitely extend beyond its defined start and end coordinates. It accepts one of the following values: [extend.left](https://www.tradingview.com/pine-script-reference/v6/#var_extend.left), [extend.right](https://www.tradingview.com/pine-script-reference/v6/#var_extend.right), [extend.both](https://www.tradingview.com/pine-script-reference/v6/#var_extend.both), or [extend.none](https://www.tradingview.com/pine-script-reference/v6/#var_extend.none) (default).

color

Specifies the color of the line drawing. The default is [color.blue](https://www.tradingview.com/pine-script-reference/v6/#var_color.blue).

style

Specifies the line's style, which can be any of the options listed in this page's [Line styles](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) section. The default value is [line.style_solid](https://www.tradingview.com/pine-script-reference/v6/#var_line.style_solid).

width
