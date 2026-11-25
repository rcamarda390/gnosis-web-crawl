---
title: "Lines and boxes: Creating boxes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Creating boxes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-14.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Creating boxes.

## Creating boxes

The [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) function creates a new [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) object to display on the chart. It has the following signatures:

```

box.new(top_left, bottom_right, border_color, border_width, border_style, extend, xloc, bgcolor, text, text_size, text_color, text_halign, text_valign, text_wrap, text_font_family, force_overlay, text_formatting) → series box

box.new(left, top, right, bottom, border_color, border_width, border_style, extend, xloc, bgcolor, text, text_size, text_color, text_halign, text_valign, text_wrap, text_font_family, force_overlay, text_formatting) → series box
```

This function's first overload includes the top_left and bottom_right parameters, which accept [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) objects representing the top-left and bottom-right corners of the box, respectively. The function copies the information from these [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to set the coordinates of the box's corners. Whether it uses the index or time fields of the top_left and bottom_right points as x-coordinates depends on the function's xloc value.

The second overload specifies left, top, right, and bottom edges of the box. The left and right parameters accept [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) values specifying the box's left and right x-coordinates, which can be bar index or time values depending on the xloc value in the function call. The top and bottom parameters accept [float](https://www.tradingview.com/pine-script-reference/v6/#type_float) values representing the box's top and bottom y-coordinates.

The function's additional parameters are identical in both overloads:

border_color

## Creating boxes (cont. 1)

Specifies the color of all four of the box's borders. The default is [color.blue](https://www.tradingview.com/pine-script-reference/v6/#var_color.blue).

border_width

Specifies the width of the borders, in pixels. Its default value is 1.

border_style

Specifies the style of the borders, which can be any of the options in the [Box styles](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) section of this page.

extend

Determines whether the box's borders extend infinitely beyond the left or right x-coordinates. It accepts one of the following values: [extend.left](https://www.tradingview.com/pine-script-reference/v6/#var_extend.left), [extend.right](https://www.tradingview.com/pine-script-reference/v6/#var_extend.right), [extend.both](https://www.tradingview.com/pine-script-reference/v6/#var_extend.both), or [extend.none](https://www.tradingview.com/pine-script-reference/v6/#var_extend.none) (default).

xloc

Determines whether the left and right edges of the box use bar index or time values as x-coordinates. The default is [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index).

In the first overload, an xloc value of [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index) means that the function will use the index fields of the top_left and bottom_right chart points, and an xloc value of [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time) means that it will use their time fields.

In the second overload, using an xloc value of [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_index) means the function treats the left and right values as bar indices, and [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_xloc.bar_time) means it will treat them as timestamps.
