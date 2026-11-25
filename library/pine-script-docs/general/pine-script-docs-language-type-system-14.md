---
title: "Type system: Value types (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Value types (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-15.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Value types (cont. 5).

## Value types (cont. 5)

Pine Script also includes several built-in [color constants](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md), such as [color.green](https://www.tradingview.com/pine-script-reference/v6/#const_color.green), [color.orange](https://www.tradingview.com/pine-script-reference/v6/#const_color.orange), [color.red](https://www.tradingview.com/pine-script-reference/v6/#const_color.red), and [color.blue](https://www.tradingview.com/pine-script-reference/v6/#const_color.blue). Note that [color.blue](https://www.tradingview.com/pine-script-reference/v6/#const_color.blue) is the default color for [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md), and it is the default value for several color properties of [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

The color namespace contains functions for retrieving color components, modifying colors, and creating new colors. For instance, scripts can use [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) to define a copy of a built-in color with different transparency, or use [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) to create a new color with specific red, green, blue, and transparency components.

Note that the red, green, and blue parameters of the [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) function expect a number from 0 to 255, where 0 means no intensity and 255 means maximum intensity. The transp parameter of [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) and [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) expects a value from 0 to 100, where 0 means fully opaque and 100 means completely transparent. Both functions automatically clamp arguments to these ranges, and they round the specified values to whole numbers.

## Value types (cont. 6)

The example below creates a new “color” value with [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb), modifies the color’s transparency based on the current day of the week with [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new), and then displays the resulting color in the chart’s background:

```
//@version=6
indicator("`color.*()` functions demo")

//@variable A color with custom red, green, and blue components. The variable's type is "const color".
color BASE_COLOR = color.rgb(0, 99, 165)

//@variable A calculated transparency value based on the current day of the week. This variable's type is "series int".
int transparency = 50 + int(40 * dayofweek / 7)

//@variable A modified copy of `BASE_COLOR` with dynamic transparency.
//          This variable's type is "series color", because its calculation depends on a "series int" value.
color modifiedColor = color.new(BASE_COLOR, transparency)

// Color the background using the `modifiedColor` value.
bgcolor(modifiedColor)
```

Note that:
- The value stored by BASE_COLOR is of the type “const color” because it depends on only “const” values. However, the modified color returned by [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new) is of the type “series color”, because the [dayofweek](https://www.tradingview.com/pine-script-reference/v6/#var_dayofweek) variable used in the calculation has the “series” [qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

To learn more about working with colors in Pine, see the [Colors](by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md) page.

#### string

Values of the “string” type contain sequences of encoded characters representing text, including letters, digits, symbols, spaces, or other Unicode characters. Scripts use strings in many ways, such as to define titles, express symbols and timeframes, create alerts and debug messages, and display text on the chart.
