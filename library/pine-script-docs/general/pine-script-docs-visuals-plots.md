---
title: "Plots"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-2.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots.

## Introduction

The [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function is the most frequently used function used to display information calculated using Pine scripts. It is versatile and can plot different styles of lines, histograms, areas, columns (like volume columns), fills, circles or crosses.

The use of [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) to create fills is explained in the page on [Fills](by-subject/pine-script-docs/general/pine-script-docs-visuals-fills.md).

This script showcases a few different uses of [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) in an overlay script:

```
//@version=6
indicator("`plot()`", "", true)
plot(high, "Dashed blue `high` line", linestyle = plot.linestyle_dashed)
plot(math.avg(close, open), "Crosses in body center", close > open ? color.lime : color.purple, 6, plot.style_cross)
plot(math.min(open, close), "Navy step line on body low point", color.navy, 3, plot.style_stepline)
plot(low, "Gray dot on `low`", color.gray, 3, plot.style_circles)

color VIOLET = #AA00FF
color GOLD   = #CCCC00
ma = ta.alma(hl2, 40, 0.85, 6)
var almaColor = color.silver
almaColor := ma > ma[2] ? GOLD : ma < ma[2]  ? VIOLET : almaColor
plot(ma, "Two-color ALMA", almaColor, 2)
```

## Introduction (cont. 1)

Note that:
- The first [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call plots a blue line across the bar highs with a dashed line style. The line uses the default width of 1 pixel.
- The second call plots crosses at the mid-point of candle bodies. The crosses are colored lime for up bars and purple for down bars. The argument 6 used for linewidth is a relative size, not a pixel value.
- The third call plots a 3-pixel-wide step line following the lowest point of candle bodies.
- The fourth call plots a gray circle at the bars’ [low](https://www.tradingview.com/pine-script-reference/v6/#var_low).
- The last plot requires some preparation. We first define our bull/bear colors, calculate an [Arnaud Legoux Moving Average](https://www.tradingview.com/support/solutions/43000594683), then make our color calculations. We initialize our color variable on bar zero only, using [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var). We initialize it to [color.silver](https://www.tradingview.com/pine-script-reference/v6/#const_color.silver), so on the dataset’s first bars, until the line is higher/lower than its value two bars ago, it is silver. Looking two bars back creates smoother color transitions than one bar back.

The next script shows other uses of [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) in a separate pane:

## Introduction (cont. 2)

```
//@version=6
indicator("Volume change", format = format.volume)

color GREEN         = #008000
color GREEN_LIGHT   = color.new(GREEN, 50)
color GREEN_LIGHTER = color.new(GREEN, 85)
color PINK          = #FF0080
color PINK_LIGHT    = color.new(PINK, 50)
color PINK_LIGHTER  = color.new(PINK, 90)

bool  barUp = ta.rising(close, 1)
bool  barDn = ta.falling(close, 1)
float volumeChange = ta.change(volume)

volumeColor = barUp ? GREEN_LIGHTER : barDn ? PINK_LIGHTER : color.gray
plot(volume, "Volume columns", volumeColor, style = plot.style_columns)

volumeChangeColor = barUp ? volumeChange > 0 ? GREEN : GREEN_LIGHT : volumeChange > 0 ? PINK : PINK_LIGHT
plot(volumeChange, "Volume change columns", volumeChangeColor, 12, plot.style_histogram)

plot(0, "Zero line", color.gray)
```
