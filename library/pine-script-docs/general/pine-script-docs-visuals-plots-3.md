---
title: "Plots: ​plot()​ parameters"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: ​plot()​ parameters."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-4.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: ​plot()​ parameters.

## ​plot()​ parameters

The [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function has the following signature:

```

plot(series, title, color, linewidth, style, trackprice, histbase, offset, join, editable, show_last, display, format, precision, force_overlay, linestyle) → plot
```

The parameters of [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) are:

series

It is the only mandatory parameter. Its argument must be of “series int/float” type. Note that because the [auto-casting](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) rules in Pine Script® convert in the “int” 🠆 “float” 🠆 “bool” direction, a “bool” type variable cannot be used as is for the series; it must be converted to an equivalent “int” or “float” type argument. For example, to plot a series based on a “bool” variable newDay, we can pass newDay ? 1 : 0 as the series argument to plot 1 when the variable is true and 0 when it is false.

title

Requires a “const string” argument, so it must be known at compile time. The string appears:
- In the script’s scale when the “Chart settings/Scales/Indicator Name Label” field is checked.
- In the Data Window.
- In the “Settings/Style” tab.
- In the dropdown of [input.source()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.source) fields.
- In the “Condition” field of the “Create Alert” dialog box, when the script is selected.
- As the column header when exporting chart data to a CSV file.

color

Accepts “series color”, so can be calculated on the fly, bar by bar. Plotting with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) as the color, or any color with a transparency of 100, is one way to hide plots when they are not needed.

linewidth

Is the plotted element’s size, but it does not apply to all styles. When a line is plotted, the unit is pixels. It has no impact when [plot.style_columns](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_columns) is used.

style

## ​plot()​ parameters (cont. 1)

The available arguments are:
- [plot.style_line](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_line) (the default): It plots a continous line using the linewidth argument in pixels for its width. It does not plot any [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values, but does draw a line through them by joining the most recent non-[na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value to the next non-[na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value. comes in.
- [plot.style_linebr](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_linebr): Allows the plotting of discontinuous lines by not plotting on [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values, and not joining such gaps.
- [plot.style_stepline](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_stepline): Plots using a staircase effect. Transitions between changes in values are done using a vertical line drawn in middle of bars, as opposed to a point-to-point diagonal joining the midpoints of bars. Can also be used to achieve an effect similar to that of [plot.style_linebr](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_linebr), but only if care is taken to plot no color on [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values.
- [plot.style_area](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_area): Plots a line of linewidth width, filling the area between the line and the histbase. The color argument is used for both the line and the fill. You can make the line a different color by using another [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call. Positive values are plotted above the histbase, negative values below it.
