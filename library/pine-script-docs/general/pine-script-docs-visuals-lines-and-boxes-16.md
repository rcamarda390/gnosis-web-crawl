---
title: "Lines and boxes: Modifying boxes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Modifying boxes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-17.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Modifying boxes.

## Modifying boxes

Multiple setter functions exist in the box.* namespace, allowing scripts to modify the properties of [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) objects:
- [box.set_top_left_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_top_left_point) and [box.set_bottom_right_point()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_bottom_right_point) respectively update the top-left and bottom-right coordinates of the id box using information from the specified point.
- [box.set_left()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_left) and [box.set_right()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_right) set the left or right x-coordinate of the id box to a new left/right value, which can be a bar index or time value depending on the box's xloc property.
- [box.set_top()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_top) and [box.set_bottom()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_bottom) set the top or bottom y-coordinate of the id box to a new top/bottom value.
- [box.set_lefttop()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_lefttop) sets the left and top coordinates of the id box, and [box.set_rightbottom()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_rightbottom) sets its right and bottom coordinates.
- [box.set_xloc()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_xloc) sets the xloc property of the id box and updates its x-coordinates to new left and right values, which represent bar index or time values accordingly.

## Modifying boxes (cont. 1)

- [box.set_border_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_border_color), [box.set_border_width()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_border_width) and [box.set_border_style()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_border_style) respectively update the color, width, and style of the id box's border.
- [box.set_extend()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_extend) sets the horizontal extend property of the id box.
- [box.set_bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_bgcolor) sets the color of the space inside the id box to a new color.
- [box.set_text()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_text), [box.set_text_size()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_text_size), [box.set_text_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_text_color), [box.set_text_halign()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_text_halign), [box.set_text_valign()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_text_valign), [box.set_text_wrap()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_text_wrap), [box.set_text_font_family()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_text_font_family), and [box.set_text_formatting()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_text_formatting) update the id box's text-related properties.

As with setter functions in the line.* namespace, all box setters modify the id box directly without returning a value, and each setter function accepts “series” arguments.
