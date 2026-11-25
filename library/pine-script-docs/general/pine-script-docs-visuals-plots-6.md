---
title: "Plots: ​plot()​ parameters (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: ​plot()​ parameters (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-7.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: ​plot()​ parameters (cont. 6).

## ​plot()​ parameters (cont. 6)

Controls the style of plotted lines, using one of the following arguments: [plot.linestyle_solid](https://www.tradingview.com/pine-script-reference/v6/#const_plot.linestyle_solid), [plot.linestyle_dashed](https://www.tradingview.com/pine-script-reference/v6/#const_plot.linestyle_dashed), or [plot.linestyle_dotted](https://www.tradingview.com/pine-script-reference/v6/#const_plot.linestyle_dotted).

This parameter only modifies lines, so the style parameter must use one of the following arguments: [plot.style_line](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_line) (the default), [plot.style_linebr](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_linebr), [plot.style_stepline](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_stepline), [plot.style_stepline_diamond](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_stepline_diamond), or [plot.style_area](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_area) for it to take effect.

## Plotting conditionally

Scripts cannot call the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function from conditional structures such as [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) blocks, but can control plots by varying their plotted values or their color. When no plot is required, you can either plot [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values, or plot values using [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) color or any color with 100 transparency (which also makes it invisible).

## Value control

One way to control the display of plots is to plot [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values when no plot is needed. Sometimes, values returned by functions such as [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) will return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values, when gaps = barmerge.gaps_on is used, for example. In both these cases it is sometimes useful to plot discontinuous lines. This script shows a few ways to do it:

```
//@version=6
indicator("Discontinuous plots", "", true)
bool plotValues = bar_index % 3 == 0
plot(plotValues ? high : na, color = color.fuchsia, linewidth = 6, style = plot.style_linebr)
plot(plotValues ? high : na)
plot(plotValues ? math.max(open, close) : na, color = color.navy, linewidth = 6, style = plot.style_cross)
plot(plotValues ? math.min(open, close) : na, color = color.navy, linewidth = 6, style = plot.style_circles)
plot(plotValues ? low : na, color = plotValues ? color.green : na, linewidth = 6, style = plot.style_stepline)
```
