---
title: "Plots: ​plot()​ parameters (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: ​plot()​ parameters (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-5.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: ​plot()​ parameters (cont. 2).

## ​plot()​ parameters (cont. 2)

- [plot.style_areabr](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_areabr): This is similar to [plot.style_area](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_area) but it doesn’t bridge over [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values. Another difference is how the indicator’s scale is calculated. Only the plotted values serve in the calculation of the y range of the script’s visual space. If only high values situated far away from the histbase are plotted, for example, those values will be used to calculate the y scale of the script’s visual space. Positive values are plotted above the histbase, negative values below it.
- [plot.style_columns](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_columns): Plots columns similar to those of the “Volume” built-in indicator. The linewidth value does not affect the width of the columns. Positive values are plotted above the histbase, negative values below it. Always includes the value of histbase in the y scale of the script’s visual space.
- [plot.style_histogram](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_histogram): Plots columns similar to those of the “Volume” built-in indicator, except that the linewidth value is used to determine the width of the histogram’s bars in pixels. Note that since linewidth requires an “input int” value, the width of the histogram’s bars cannot vary bar to bar. Positive values are plotted above the histbase, negative values below it. Always includes the value of histbase in the y scale of the script’s visual space.

## ​plot()​ parameters (cont. 3)

- [plot.style_circles](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_circles) and [plot.style_cross](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_cross): These plot a shape that is not joined across bars unless join = true is also used. For these styles, the linewidth argument becomes a relative sizing measure — its units are not pixels.

trackprice

The default value of this is false. When it is true, a dotted line made up of small squares will be plotted the full width of the script’s visual space. It is often used in conjuction with show_last = 1, offset = -99999 to hide the actual plot and only leave the residual dotted line.

histbase

It is the reference point used with [plot.style_area](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_area), [plot.style_columns](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_columns) and [plot.style_histogram](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_histogram). It determines the level separating positive and negative values of the series argument. It cannot be calculated dynamically, as an “input int/float” is required.

offset

This allows shifting the plot in the past/future using a negative/positive offset in bars. The value cannot change during the script’s execution.

join

This only affect styles [plot.style_circles](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_circles) or [plot.style_cross](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_cross). When true, the shapes are joined by a one-pixel line.

editable

This boolean parameter controls whether or not the plot’s properties can be edited in the “Settings/Style” tab. Its default value is true.

show_last
