---
title: "Visuals: How can I use colors in my indicator plots?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: How can I use colors in my indicator plots?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-9.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: How can I use colors in my indicator plots?.

## How can I use colors in my indicator plots?

The strategic use of color in indicator plots helps comprehension, pattern and trend recognition, and differentiation of categories or values. For example, different hues can represent different data thresholds, and gradients can indicate increases or decreases in values. When a script transforms numbers into colors in an intelligent way, it enhances the user’s ability to spot anomalies, trends, and significant data points. Here are some Pine features that script authors can use to work with colors:

Predefined colors

Without needing to specify hexadecimal or RGB (Red Green Blue) values, programmers can use predefined [color constants](https://www.tradingview.com/pine-script-docs/concepts/colors/#constant-colors), such as [color.red](https://www.tradingview.com/pine-script-reference/v6/#var_color.red). In the Pine Editor, clicking the automatically generated color swatch next to a color constant opens up a color picker; choosing a different color from the picker updates the code that defines the color.

Custom colors

For a more personalized appearance, programmers can create custom colors, either by specifying a hexadecimal code, or by using the [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) function to specify the RGB values. For the hexadecimal and RGB equivalents of the built-in color constants, see the table in the [Constant colors](https://www.tradingview.com/pine-script-docs/concepts/colors/#constant-colors) section.

Transparency settings

The [color.new()](https://www.tradingview.com/pine-script-docs/concepts/colors/#colornew) function can create colors with a specific transparency. The transp parameter can even take series values, meaning that a single color declaration can provide a color with dynamic transparency.

Conditional coloring

## How can I use colors in my indicator plots? (cont. 1)

Scripts can assign different colors to variables based on logical conditions. Programmers can use [conditional colors](https://www.tradingview.com/pine-script-docs/concepts/colors/#conditional-coloring) to color plots, fills, shapes, drawings, or the chart background differently on different bars.

Gradient transitions

The [color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color%7Bdot%7Dfrom_gradient) function creates color gradients that can highlight shifts in data values while ensuring a smooth transition between colors. For detailed guidance and innovative examples on implementing gradients, consult the [Color Gradient Framework](https://www.tradingview.com/script/hqH4YIFa-Color-Gradient-Framework-PineCoders/) by PineCoders.

Fills

Scripts can [create shaded areas](https://www.tradingview.com/pine-script-docs/concepts/fills/) between lines, plots, or hlines, as well as within boxes and polylines. Fills can be especially useful for highlighting ranges, zones, or contrasts.

In our example script below, we use various color display techniques such as conditional colors, fills, and gradients to depict areas of rising or falling values, as well as overbought and oversold levels. The script automatically recognizes whether the user’s chart background is light or dark, and adjusts the color scheme accordingly. For a light theme, it captures the ambiance of a day at the beach with coastal teal and coral hues, while for a dark theme, it reflects the vibrant neon hues of city nightlife:
