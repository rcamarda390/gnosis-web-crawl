---
title: "Colors: Maintaining automatic color selectors"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/colors
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Colors: Maintaining automatic color selectors."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-9.md
---

# Colors

> Source: https://www.tradingview.com/pine-script-docs/visuals/colors · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Colors: Maintaining automatic color selectors.

## Maintaining automatic color selectors

Under certain conditions, Pine Script can automatically display all of the colors used in a script’s plots in the “Settings/Style” menu. These plots are graphics created by all plot*() functions, [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor), and [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor). The user can change the colors using a color picker. This feature allows colors in scripts to be customized without any extra code.

For example, this simple script has a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) that is colored either teal or red, depending on the relationship between the bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) and [open](https://www.tradingview.com/pine-script-reference/v6/#var_open). The script does not specify that these colors should be editable, nor does it create any color-related inputs. Nevertheless, Pine Script automatically displays the colors in the “Settings/Style” menu and allows the user to change them, along with the style of the plot:

```
//@version=6
indicator("Color picker showcase")
plotColor = close > open ? color.teal : color.red
plot(close, color = plotColor)
```

TipTo prevent the user from changing the color or the type of a plot from a script’s “Settings/Style” tab, include editable = false in the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call.

## Maintaining automatic color selectors (cont. 1)

The colors in the above script can be automatically displayed in this way because they are not dynamically calculated and are known as soon as the script has finished compiling. All colors of the [“const”](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) type, and all colors of type [“input”](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that are not modified via the [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) or [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) functions can be automatically displayed like this.

NoteIf [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) and [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) functions use a “const color” and other “const” parameters, color modifications are calculated during the script’s compilation, not at its runtime. As a result, they are available when the script finishes compiling and can be displayed in the “Settings/Style” tab.

However, if even a single calculated color is of type “simple color” or “series color”, or if an “input color” is passed to [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) or [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb), all colors are calculated in the script’s runtime, and no color pickers are available in the “Style” section.
