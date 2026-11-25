---
title: "Overview: ​plotshape()​ and ​plotchar()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: ​plotshape()​ and ​plotchar()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-12.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: ​plotshape()​ and ​plotchar()​.

## ​plotshape()​ and ​plotchar()​

The [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) and [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) functions plot a series across the chart, like [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot), but using a wide range of shapes and characters.

The [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) function displays specific shape.* styles like crosses, circles, and triangles, while [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) displays any single alphanumeric or symbol Unicode character. See the table in the [plotshape()](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) section of the [Text and shapes](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) page for all available shape.* styles.

Like other [plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), these plots are connected to the main series. They produce one plot value per bar, which can also appear in the status line and Data Window. Both functions accept “int” and “float” series, like [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot), and additionally support “bool” series to display conditional plots.

For instance, the built-in [Moon phases](https://www.tradingview.com/support/solutions/43000599884-moon-phases/) indicator uses [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) to conditionally draw circles above or below the chart bars, which represent when a new or full moon occurs:

## ​plotshape()​ and ​plotchar()​ (cont. 1)

Both [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) and [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) have several location options, which can use either relative or absolute chart positions:
- They can plot graphics at absolute price positions, corresponding to each series value.
- They can position graphics near each bar in the main series, either above or below the bars.
- They can anchor graphics to the pane itself, either at the top or bottom of the pane.

The Moon Phases indicator above uses [location.abovebar](https://www.tradingview.com/pine-script-reference/v6/#const_location.abovebar) and [location.belowbar](https://www.tradingview.com/pine-script-reference/v6/#const_location.belowbar) arguments to position the circle plots near each bar at an automatic, consistent distance, regardless of the bar’s price fluctuation or the [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) series value.

Relative positioning also makes [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) and [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) useful for [debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) numeric values or conditions. These functions can plot series values at a different scale than the chart bars without interfering with the chart scale, unlike [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) series. Hovering over a bar can verify its numeric series value in the status line or Data Window – these locations show 0 as the numeric result if there is no visual marker on this particular bar. The functions do not display a visual marker when the series value is false or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), and they also hide the marker for a 0 value in “int”/“float” series when using relative positioning.
