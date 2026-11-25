---
title: "Plots: Color control (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: Color control (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-10.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: Color control (cont. 2).

## Color control (cont. 2)

Note that:
- We use pivotHigh = fixnan(ta.pivothigh(3,3)) to hold our pivot values. Because [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivothigh) only returns a value when a new pivot is found, we use [fixnan()](https://www.tradingview.com/pine-script-reference/v6/#fun_fixnan) to fill the gaps with the last pivot value returned. The gaps here refer to the [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivothigh) returns when no new pivot is found.
- Our pivots are detected three bars after they occur because we use the argument 3 for both the leftbars and rightbars parameters in our [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivothigh) call.
- The last plot is plotting a continuous value, but it is setting the plot’s color to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) when the pivot’s value changes, so the plot isn’t visible then. Because of this, a visible plot will only appear on the bar following the one where we plotted using [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) color.
- The blue dot indicates when a new high pivot is detected and no plot is drawn between the preceding bar and that one. Note how the pivot on the bar indicated by the arrow has just been detected in the realtime bar, three bars later, and how no plot is drawn. The plot will only appear on the next bar, making the plot visible four bars after the actual pivot.

## Levels

The [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function plots horizontal lines at fixed levels (see the page on [Levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-levels.md)). The [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline) function is useful because it has some unique line styles that are not available with [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot), and is often more performant than similar [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) lines. However, it also has some limitations, namely that it does not accept “series color” arguments, and that its price parameter requires an “input int/float” type, so it cannot vary during the script’s execution. In cases where scripts need to use dynamically calculated prices or colors, the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function can create similar horizontal levels.

You can plot levels with [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) in a few different ways. This script shows a [CCI](https://www.tradingview.com/support/solutions/43000502001) indicator with levels plotted using [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot):

```
//@version=6
indicator("CCI levels with `plot()`")
plot(ta.cci(close, 20))
plot(0,  "Zero", color.gray, 1, plot.style_circles)
plot(bar_index % 2 == 0 ?  100 : na,  "100", color.lime, 1, plot.style_linebr)
plot(bar_index % 2 == 0 ? -100 : na, "-100", color.fuchsia, 1, plot.style_linebr)
plot( 200,  "200", color.green, 2, trackprice = true, show_last = 1, offset = -99999)
plot(-200, "-200", color.red,   2, trackprice = true, show_last = 1, offset = -99999)
plot( 300,  "300", color.new(color.green, 50), 1)
plot(-300, "-300", color.new(color.red, 50),   1)
```
