---
title: "Levels"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/levels
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Levels."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-levels-2.md
---

# Levels

> Source: https://www.tradingview.com/pine-script-docs/visuals/levels · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Levels.

## ​hline()​ levels

Levels are lines plotted using the [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function. It is designed to plot horizontal levels using a single color, i.e., it does not change on different bars. See the [Levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) section of the page on [plot()](https://www.tradingview.com/pine-script-reference/v6/#plot) for alternative ways to plot levels when [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) won’t do what you need.

The function has the following signature:

```

hline(price, title, color, linestyle, linewidth, editable, display) → hline
```

[hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) has a few constraints when compared to [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot):
- Since the function’s objective is to plot horizontal lines, its price parameter requires an “input int/float” argument, which means that “series float” values such as [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) or dynamically-calculated values cannot be used.
- Its color parameter requires an “input color” argument, which precludes the use of dynamic colors, i.e., colors calculated on each bar — or “series color” values.
- Three different line styles are supported through the linestyle parameter: [hline.style_solid](https://www.tradingview.com/pine-script-reference/v6/#const_hline.style_solid), [hline.style_dotted](https://www.tradingview.com/pine-script-reference/v6/#const_hline.style_dotted) and [hline.style_dashed](https://www.tradingview.com/pine-script-reference/v6/#const_hline.style_dashed).

Let’s see [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) in action in the “True Strength Index” indicator:

## ​hline()​ levels (cont. 1)

```
//@version=6
indicator("TSI")
myTSI = 100 * ta.tsi(close, 25, 13)

hline( 50, "+50",  color.lime)
hline( 25, "+25",  color.green)
hline(  0, "Zero", color.gray, linestyle = hline.style_dotted)
hline(-25, "-25",  color.maroon)
hline(-50, "-50",  color.red)

plot(myTSI)
```

Note that:
- We display 5 levels, each of a different color.
- We use a different line style for the zero centerline.
- We choose colors that will work well on both light and dark themes.
- The usual range for the indicator’s values is +100 to -100. Since the [ta.tsi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dtsi) built-in returns values in the +1 to -1 range, we make the adjustment in our code.

## Fills between levels

The space between two levels plotted with [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) can be colored using [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill). Keep in mind that both plots must have been plotted with [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline).

Let’s put some background colors in our TSI indicator:

```
//@version=6
indicator("TSI")
myTSI = 100 * ta.tsi(close, 25, 13)

plus50Hline  = hline( 50, "+50",  color.lime)
plus25Hline  = hline( 25, "+25",  color.green)
zeroHline    = hline(  0, "Zero", color.gray, linestyle = hline.style_dotted)
minus25Hline = hline(-25, "-25",  color.maroon)
minus50Hline = hline(-50, "-50",  color.red)

// ————— Function returns a color in a light shade for use as a background.
fillColor(color col) =>
    color.new(col, 90)

fill(plus50Hline,  plus25Hline,  fillColor(color.lime))
fill(plus25Hline,  zeroHline,    fillColor(color.teal))
fill(zeroHline,    minus25Hline, fillColor(color.maroon))
fill(minus25Hline, minus50Hline, fillColor(color.red))

plot(myTSI)
```
