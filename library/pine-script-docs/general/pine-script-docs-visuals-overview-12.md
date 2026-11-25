---
title: "Overview: ​plotshape()​ and ​plotchar()​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/overview
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Overview: ​plotshape()​ and ​plotchar()​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-overview-13.md
---

# Overview

> Source: https://www.tradingview.com/pine-script-docs/visuals/overview · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Overview: ​plotshape()​ and ​plotchar()​ (cont. 2).

## ​plotshape()​ and ​plotchar()​ (cont. 2)

For example, suppose we have a script overlayed in the main pane, and part of its logic generates an “int” series of 0 or 1 values based on some testCondition. Using [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) with a relative location argument quickly verifies that the condition occurs where expected as the function plots a visual marker only when the series value is 1. Otherwise, plotting with the absolute series locations would distort the main price scale to accommodate a marker appearing on every bar at the low price levels 0.00 and 1.00:

```
//@variable An "int" series where the value is either `0` or `1`.
int mySeries = testCondition ? 1 : 0

// To verify `mySeries`, plot a "!" character at the bottom of the pane only if `mySeries` is `1`.
plotchar(mySeries, "Debugging series", "!", location = location.bottom)
```

The [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) and [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) functions can also display text alongside their shapes. Unlike for [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), the string must be of type “const”, so the value cannot be dynamic and cannot represent series: the same text appears for all the points in the plot.

## ​plotarrow()​

Similar to [plotshape() and plotchar()](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), the [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) function plots a series across the chart that presents graphic information using an arrow shape.

A single [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) call plots an arrow on every bar, setting each arrow’s direction, position, and length based on the bar’s value in the plot series. Like other [plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), an arrow’s numeric value can also display in the script’s status line and Data Window.

The [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) function is useful for visualizing changes in the directionality and magnitude of “int” or “float” series values across the chart. The underlying series can be at a different scale than the chart bars without visually distorting the main chart scale.

Unlike [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) or [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), the [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) function cannot display text and doesn’t accept “bool” series. However, the function can still achieve a conditional arrow plot by using [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values for its series on certain bars.

## ​plotarrow()​ (cont. 1)

This simple example indicator uses [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow) to visualize a barGap series, where each arrow represents the price difference between the current bar’s [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) and the previous bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close). The function call automatically sets the locations of all the arrows, plotting positive-value arrows below bars and negative-value arrows above bars, and adjusts their lengths relative to the other values in the barGap series:

```
//@version=6
indicator("`plotarrow()` demo", overlay = true)

//@variable The difference between the current `open` and previous `close`.
float barGap = open - close[1]
plotarrow(barGap, "Bar gap", color.rgb(0, 187, 212, 40), color.rgb(223, 64, 251, 40))
```
