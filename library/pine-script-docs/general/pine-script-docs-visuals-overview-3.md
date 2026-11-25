---
title: "Overview: Display in other locations"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: Display in other locations."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-4.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: Display in other locations.

## Display in other locations

Plots can display results in locations other than the chart pane, unlike drawings. The last numeric value of a plot can display in the price scale. The script’s status line and the Data Window can display plot values for specific bars, and the values update as the user hovers over different bars:

In one script, plots can display their results in different places by using different arguments for the display parameter for each plot function. For example, a script can display one plot’s results in all locations, display another plot everywhere but the status line, and create a third plot with no visible display.

The plot*() functions accept multiple display.* arguments and support addition and subtraction to combine arguments for further customization. Other, numerically simpler plot visuals like [horizontal levels](by-subject/pine-script-docs/general/pine-script-docs-visuals-levels.md), [fills](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), and [coloring functions](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) have only two display states: they either display a pane visual ([display.all](https://www.tradingview.com/pine-script-reference/v6/#const_display.all)) or are hidden ([display.none](https://www.tradingview.com/pine-script-reference/v6/#const_display.none)).

This simple demonstration script uses various plot visuals and display locations to plot the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices, plot the difference between them (barCO), and to signal when that difference is greater than 5:

## Display in other locations (cont. 1)

```
//@version=6
indicator("Plot visuals display demo", overlay = false)

//@variable The difference between the bar's `open` and `close` prices.
float barCO = close - open

// Horizontal lines and fills have only two possible `display` states.
h1 = hline(125, "Level 125", linewidth = 2, display = display.none)
h2 = hline(100, "Level 100", linewidth = 2, display = display.all)
fill(h1, h2, color = color.new(color.blue, 90), display = display.all)

// `plot*()` visuals accept multiple `display` options and support addition and subtraction.
plot(close, "Close", color.blue,   3, display = display.all)
plot(open,  "Open",  color.orange, 3, display = display.all - display.pane)
plotarrow(barCO, "Bar CO", color.green, color.red, display = display.status_line + display.data_window)
plotshape(barCO > 5, "Large CO", shape.circle, location.abovebar, color.fuchsia, display = display.pane)
```

Note that:
- Although there are no arrows visible in the script pane, the [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) call still calculates and plots the barCO values on every bar, as indicated by the “Bar CO” result in the Data Window and the matching green result in the status line.
- Since plotshape(barCO > 5) uses a “bool” series, the plot’s numeric results can only be 1 or 0 on any bar. We set it to display only in the chart pane because that’s our most useful visual signal for this plot. Being selective with display options can help to keep results in any one location free from clutter.

TipScripts can also use display.* arguments to show or hide [input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) values next to the script title in the status line and Data Window.
