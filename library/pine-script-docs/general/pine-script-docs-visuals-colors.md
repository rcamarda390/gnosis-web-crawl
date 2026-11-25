---
title: "Colors"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/colors
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Colors."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-2.md
---

# Colors

> Source: https://www.tradingview.com/pine-script-docs/visuals/colors · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Colors.

## Introduction

Script visuals can play a critical role in the usability of the indicators we write in Pine Script®. Well-designed plots and drawings make indicators easier to use and understand. Good visual designs establish a visual hierarchy that allows the more important information to stand out, and the less important one to not get in the way.

Using colors in Pine can be as simple as you want, or as involved as your concept requires. The 4,294,967,296 possible assemblies of color and transparency available in Pine Script can be applied to:
- Any element you can plot or draw in an indicator’s visual space, be it lines, fills, text or candles.
- The background of a script’s visual space, whether the script is running in its own pane, or in overlay mode on the chart.
- The color of bars or the body of candles appearing on a chart.

A script can only color the elements it places in its own visual space. The only exception to this rule is that a pane indicator can color chart bars or candles.

Pine Script has built-in colors such as [color.green](https://www.tradingview.com/pine-script-reference/v6/#const_color.green), as well as functions like [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb) which allow you to dynamically generate any color in the RGBA color space.

## Transparency

Each color in Pine Script is defined by four values:
- Its red, green and blue components (0-255), following the [RGB color model](https://en.wikipedia.org/wiki/RGB_color_space).
- Its transparency (0-100), often referred to as the Alpha channel outside Pine, as defined in the [RGBA color model](https://en.wikipedia.org/wiki/RGBA_color_model). Even though transparency is expressed in the 0-100 range, its value can be a “float” when used in functions, which gives you access to the 256 underlying values of the alpha channel.

The transparency of a color defines how opaque it is: zero is fully opaque, 100 makes the color — whichever it is — invisible. Modulating transparency can be crucial in more involved color visuals or when using backgrounds, to control which colors dominate the others, and how they mix together when superimposed.

## Constant colors

There are 17 built-in colors in Pine Script. This table lists their names, hexadecimal equivalent, and RGB values as arguments to [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb):

| Name | Hex | RGB values |
| color.aqua | #00BCD4 | color.rgb(0, 188, 212) |
| color.black | #363A45 | color.rgb(54, 58, 69) |
| color.blue | #2196F3 | color.rgb(33, 150, 243) |
| color.fuchsia | #E040FB | color.rgb(224, 64, 251) |
| color.gray | #787B86 | color.rgb(120, 123, 134) |
| color.green | #4CAF50 | color.rgb(76, 175, 80) |
| color.lime | #00E676 | color.rgb(0, 230, 118) |
| color.maroon | #880E4F | color.rgb(136, 14, 79) |
| color.navy | #311B92 | color.rgb(49, 27, 146) |
| color.olive | #808000 | color.rgb(128, 128, 0) |
| color.orange | #FF9800 | color.rgb(255, 152, 0) |
| color.purple | #9C27B0 | color.rgb(156, 39, 176) |
| color.red | #F23645 | color.rgb(242, 54, 69) |
| color.silver | #B2B5BE | color.rgb(178, 181, 190) |
| color.teal | #089981 | color.rgb(8, 153, 129) |
| color.white | #FFFFFF | color.rgb(255, 255, 255) |
| color.yellow | #FDD835 | color.rgb(253, 216, 53) |

The following script shows three different ways to express [color.olive](https://www.tradingview.com/pine-script-reference/v6/#const_color.olive) with 40% transparency. All three methods are functionally equivalent:

```
//@version=6
indicator("Constant colors demo", overlay = true)

// Create a plot using the hex color code equivalent for `color.olive` with `99` as the alpha value (60% opacity).
plot(ta.sma(close, 10), "10-bar SMA", #80800099, 3)
// Create a plot using `color.new()` to modify `color.olive` with 40% transparency.
plot(ta.sma(close, 30), "30-bar SMA", color.new(color.olive, 40), 3)
// Create a plot using `color.rgb()` with the `r`, `g`, and `b` components of `color.olive` and 40% transparency.
plot(ta.sma(close, 50), "50-bar SMA", color.rgb(128, 128, 0, 40), 3)
```
