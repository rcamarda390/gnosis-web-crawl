---
title: "Colors: Conditional coloring (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/colors
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Colors: Conditional coloring (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-4.md
---

# Colors

> Source: https://www.tradingview.com/pine-script-docs/visuals/colors · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Colors: Conditional coloring (cont. 2).

## Conditional coloring (cont. 2)

When we test the value returned by the pivot function for [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) using the [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) function, we allow the value returned to be assigned to the pHi or pLo variables only when it is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), otherwise the previous value of the variable is simply reassigned to it, which has no impact on its value. Keep in mind that previous values of pHi and pLo are preserved bar to bar because we use the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword when initializing them, which causes the initialization to only occur on the first bar.

All that’s left to do next is, when we plot our lines, to insert a ternary conditional statement that will yield [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) for the color when the pivot value changes, or the color selected in the script’s inputs when the pivot level does not change.

## Calculated colors

Using functions like [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new), [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) and [color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.from_gradient), one can build colors on the fly, as the script executes bar to bar.

[color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) is most useful when you need to generate different transparency levels from a base color.

[color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) is useful when you need to build colors dynamically from red, green, blue, or tranparency components. While [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) creates a color, its sister functions [color.r()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.r), [color.g()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.g), [color.b()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.b) and [color.t()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.t) can be used to extract the red, green, blue or transparency values from a color, which can in turn be used to generate a variant.

[color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.from_gradient) is useful to create linear gradients between two base colors. It determines which intermediary color to use by evaluating a source value against minimum and maximum values.

## color.new()

Let’s put [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) to use to create different transparencies for volume columns using one of two bull/bear base colors:

```
//@version=6
indicator("Volume")
// We name our color constants to make them more readable.
var color GOLD_COLOR   = #CCCC00ff
var color VIOLET_COLOR = #AA00FFff
color bullColorInput = input.color(GOLD_COLOR,   "Bull")
color bearColorInput = input.color(VIOLET_COLOR, "Bear")
int levelsInput = input.int(10, "Gradient levels", minval = 1)
// We initialize only once on bar zero with `var`, otherwise the count would reset to zero on each bar.
var float riseFallCnt = 0
// Count the rises/falls, clamping the range to: 1 to `i_levels`.
riseFallCnt := math.max(1, math.min(levelsInput, riseFallCnt + math.sign(volume - nz(volume[1]))))
// Rescale the count on a scale of 80, reverse it and cap transparency to <80 so that colors remains visible.
float transparency = 80 - math.abs(80 * riseFallCnt / levelsInput)
// Build the correct transparency of either the bull or bear color.
color volumeColor = color.new(close > open ? bullColorInput : bearColorInput, transparency)
plot(volume, "Volume", volumeColor, 1, plot.style_columns)
```
