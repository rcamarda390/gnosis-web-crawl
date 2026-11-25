---
title: "Lines and boxes: Box styles"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Box styles."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-20.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Box styles.

## Box styles

Users can include one of the following line.style_* variables in their [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) or [box.set_border_style()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_border_style) function calls to set the border styles of boxes drawn by their scripts:

|  Argument |  Box |
|  line.style_solid |   |
|  line.style_dotted |   |
|  line.style_dashed |   |

## Reading box values

The box.* namespace features getter functions that allow scripts to retrieve coordinate values from a box instance:
- [box.get_left()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.get_left) and [box.get_right()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.get_right) respectively get the x-coordinates of the left and right edges of the id box. Whether the value returned represents a bar index or time value depends on the box's xloc property.
- [box.get_top()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.get_top) and [box.get_bottom()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.get_bottom) respectively get the top and bottom y-coordinates of the id box.

The example below draws boxes to visualize hypothetical price ranges over a period of length bars. At the start of each new period, it uses the average candle range multiplied by the scaleFactor input to calculate the corner points of a box centered at the [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2) price with an initialRange height. After drawing the first box, it creates numberOfBoxes - 1 new boxes inside a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop.

Within each loop iteration, the script gets the lastBoxDrawn reference by retrieving the last element from the read-only [box.all](https://www.tradingview.com/pine-script-reference/v6/#var_box.all) array, then calls [box.get_top()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.get_top) and [box.get_bottom()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.get_bottom) to get the y-coordinates of the referenced box. It uses these values to calculate the coordinates for a new box that’s scaleFactor times taller than the previous:
