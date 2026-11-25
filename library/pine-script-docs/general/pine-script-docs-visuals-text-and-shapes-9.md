---
title: "Text and shapes: Positioning labels"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Text and shapes: Positioning labels."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes-10.md
---

# Text and shapes

> Source: https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Text and shapes: Positioning labels.

## Positioning labels

Labels are positioned on the chart according to x (bars) and y (price) coordinates. Five parameters affect this behavior: x, y, xloc, yloc and style:

x

Is either a bar index or a time value. When a bar index is used, the value can be offset in the past or in the future (up to a maximum of 500 bars in the future and 10,000 bars in the past). Past or future offsets can also be calculated when using time values. The x value of an existing label can be modified using [label.set_x()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_x) or [label.set_xy()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_xy).

xloc

Is either [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_index) (the default) or [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_time). It determines which type of argument must be used with x. With [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_index), x must be an absolute bar index. With [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#const_xloc.bar_time), x must be a UNIX time in milliseconds corresponding to the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) value of a bar's [open](https://www.tradingview.com/pine-script-reference/v6/#var_open). The xloc value of an existing label can be modified using [label.set_xloc()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_xloc).

y

## Positioning labels (cont. 1)

Is the price level where the label is positioned. It is only taken into account with the default yloc value of [yloc.price](https://www.tradingview.com/pine-script-reference/v6/#const_yloc.price). If yloc is [yloc.abovebar](https://www.tradingview.com/pine-script-reference/v6/#const_yloc.abovebar) or [yloc.belowbar](https://www.tradingview.com/pine-script-reference/v6/#const_yloc.belowbar) then the y argument is ignored. The y value of an existing label can be modified using [label.set_y()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_y) or [label.set_xy()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_xy).

yloc

Can be [yloc.price](https://www.tradingview.com/pine-script-reference/v6/#const_yloc.price) (the default), [yloc.abovebar](https://www.tradingview.com/pine-script-reference/v6/#const_yloc.abovebar) or [yloc.belowbar](https://www.tradingview.com/pine-script-reference/v6/#const_yloc.belowbar). The argument used for y is only taken into account with [yloc.price](https://www.tradingview.com/pine-script-reference/v6/#const_yloc.price). The yloc value of an existing label can be modified using [label.set_yloc()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_yloc).

style

The argument used has an impact on the visual appearance of the label and on its position relative to the reference point determined by either the y value or the top/bottom of the bar when [yloc.abovebar](https://www.tradingview.com/pine-script-reference/v6/#const_yloc.abovebar) or [yloc.belowbar](https://www.tradingview.com/pine-script-reference/v6/#const_yloc.belowbar) are used. The style of an existing label can be modified using [label.set_style()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.set_style).

These are the available style arguments:
