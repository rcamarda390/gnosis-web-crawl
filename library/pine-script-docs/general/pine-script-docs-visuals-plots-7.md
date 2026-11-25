---
title: "Plots: Value control (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/plots
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Plots: Value control (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-plots-8.md
---

# Plots

> Source: https://www.tradingview.com/pine-script-docs/visuals/plots · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Plots: Value control (cont. 1).

## Value control (cont. 1)

Note that:
- We define the condition determining when we plot using bar_index % 3 == 0, which becomes true when the remainder of the division of the bar index by 3 is zero. This will happen every three bars.
- In the first plot, we use [plot.style_linebr](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_linebr), which plots the fuchsia line on highs. It is centered on the bar’s horizontal midpoint.
- The second plot shows the result of plotting the same values, but without using special care to break the line. What’s happening here is that the thin blue line of the plain [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call is automatically bridged over [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values (or gaps), so the plot does not interrupt.
- We then plot navy blue crosses and circles on the body tops and bottoms. The [plot.style_circles](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_circles) and [plot.style_cross](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_cross) style are a simple way to plot discontinuous values, e.g., for stop or take profit levels, or support & resistance levels.
- The last plot in green on the bar lows is done using [plot.style_stepline](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_stepline). Note how its segments are wider than the fuchsia line segments plotted with [plot.style_linebr](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_linebr). Also note how on the last bar, it only plots halfway until the next bar comes in.
- The plotting order of each plot is controlled by their order of appearance in the script.

## Value control (cont. 2)

This script shows how you can restrict plotting to bars after a user-defined date. We use the [input.time()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.time) function to create an input widget allowing script users to select a date and time, using Jan 1st 2021 as its default value:

```
//@version=6
indicator("", "", true)
startInput = input.time(timestamp("2021-01-01"))
plot(time > startInput ? close : na)
```
