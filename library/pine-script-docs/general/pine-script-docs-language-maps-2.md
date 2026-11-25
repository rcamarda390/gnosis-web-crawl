---
title: "Maps: Using ​var​ and ​varip​ keywords"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps: Using ​var​ and ​varip​ keywords."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-3.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps: Using ​var​ and ​varip​ keywords.

## Using ​var​ and ​varip​ keywords

Users can include the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keywords to instruct their scripts to declare a map variable on only one bar instead of on every execution of the variable’s scope. Variables that use these keywords point to the same map instances on each script execution until explicitly reassigned.

For example, this script declares a colorMap variable to reference a map that holds pairs of [string](https://www.tradingview.com/pine-script-reference/v6/#type_string) keys and [color](https://www.tradingview.com/pine-script-reference/v6/#type_color) values on the first chart bar. The script plots a calculated oscillator series in a separate pane. It uses the “color” values put into the map on the first bar to color the plot on every bar:

```
//@version=6
indicator("var map demo")

//@variable A map associating color values with string keys.
var colorMap = map.new<string, color>()

// Put `<string, color>` pairs into `colorMap` on the first bar.
if bar_index == 0
    colorMap.put("Bull", color.green)
    colorMap.put("Bear", color.red)
    colorMap.put("Neutral", color.gray)

//@variable The 14-bar RSI of `close`.
float oscillator = ta.rsi(close, 14)

//@variable The color of the `oscillator`.
color oscColor = switch
    oscillator > 50 => colorMap.get("Bull")
    oscillator < 50 => colorMap.get("Bear")
    =>                 colorMap.get("Neutral")

// Plot the `oscillator` using the `oscColor` from our `colorMap`.
plot(oscillator, "Histogram", oscColor, 2, plot.style_histogram, histbase = 50)
plot(oscillator, "Line", oscColor, 3)
```

Notice

## Using ​var​ and ​varip​ keywords (cont. 1)

Map variables declared using [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) behave similarly to those declared using [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var), with two key differences. Firstly, the maps that they reference can finalize updates to their key-value pairs on any available tick – not only on a bar’s closing tick. Secondly, maps referenced by [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variables can store only the following types of data:
- Values of any [fundamental type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- IDs of the [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint), or [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) type.
- References to objects of a [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that have fields for storing only data of either of the above types or the IDs of other [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) containing only these types.
