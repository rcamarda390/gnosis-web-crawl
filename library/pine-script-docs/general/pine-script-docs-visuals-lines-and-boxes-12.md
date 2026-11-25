---
title: "Lines and boxes: Filling the space between lines (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Lines and boxes: Filling the space between lines (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes-13.md
---

# Lines and boxes

> Source: https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Lines and boxes: Filling the space between lines (cont. 1).

## Filling the space between lines (cont. 1)

```
//@version=6
indicator("Filling the space between lines demo", "Simple linreg channel", true)

//@variable The number of bars in the linear regression calculation.
int lengthInput = input.int(100)

//@variable The basis line of the regression channel.
var line basisLine = line.new(na, na, na, na, extend = extend.right, color = chart.fg_color, width = 2)
//@variable The channel's upper line.
var line upperLine = line.new(na, na, na, na, extend = extend.right, color = color.teal, width = 2)
//@variable The channel's lower line.
var line lowerLine = line.new(na, na, na, na, extend = extend.right, color = color.maroon, width = 2)

//@variable A linefill instance that fills the space between the `basisLine` and `upperLine`.
var linefill upperFill = linefill.new(basisLine, upperLine, color.new(color.teal, 80))
//@variable A linefill instance that fills the space between the `basisLine` and `lowerLine`.
var linefill lowerFill = linefill.new(basisLine, lowerLine, color.new(color.maroon, 80))

// Update the `basisLine` coordinates with current linear regression values.
basisLine.set_xy1(bar_index + 1 - lengthInput, ta.linreg(close, lengthInput, lengthInput - 1))
basisLine.set_xy2(bar_index, ta.linreg(close, lengthInput, 0))

//@variable The channel's standard deviation.
float stDev = 0.0
for i = 0 to lengthInput - 1
    stDev += math.pow(close[i] - line.get_price(basisLine, bar_index - i), 2)
stDev := math.sqrt(stDev / lengthInput) * 2.0

// Update the `upperLine` and `lowerLine` using the values from the `basisLine` and the `stDev`.
upperLine.set_xy1(basisLine.get_x1(), basisLine.get_y1() + stDev)
upperLine.set_xy2(basisLine.get_x2(), basisLine.get_y2() + stDev)
lowerLine.set_xy1(basisLine.get_x1(), basisLine.get_y1() - stDev)
lowerLine.set_xy2(basisLine.get_x2(), basisLine.get_y2() - stDev)
```

## Filling the space between lines (cont. 2)

To learn more about the [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill) type, see [this](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) section of the [Fills](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md) page.

## Boxes

The built-ins in the box.* namespace create and manage [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) objects:
- The [box.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.new) function creates a new box.
- The box.set_*() functions modify box properties.
- The box.get_*() functions retrieve values from a box instance.
- The [box.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.copy) function clones a box instance.
- The [box.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.delete) function deletes a box instance.
- The [box.all](https://www.tradingview.com/pine-script-reference/v6/#var_box.all) variable references a read-only [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing the IDs of all boxes displayed by the script. The array’s size depends on the max_boxes_count of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement and the number of boxes the script has drawn.

As with [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md), users can call box.set_*(), box.get_*(), [box.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.copy), and [box.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.delete) built-ins as functions or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md).
