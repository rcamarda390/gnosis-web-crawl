---
title: "Visuals: Using plots"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: Using plots."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-3.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: Using plots.

## Using plots

The [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function connects consecutive data points with straight lines.

The default value of the style argument for the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function is plot.style_line. This style of plot connects the plotted points on either side of bars that have [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) series values to each other with a line. If the points are at different heights, the lines are diagonal.

The functions [ta.pivotlow()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivotlow) and [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivothigh) return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) for all bars except those with identified pivots. The following example script draws diagonal lines joining pivot highs and lows using [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot).

## Using plots (cont. 1)

```
//@version=6
indicator("Diagonal plots", overlay = true)

// User input to define the number of bars to look back and forwards to define pivots.
int pivotBarsInput = input.int(5, "Pivot Bars")

// Find the value of pivot lows and highs. The value is `na` if the current bar is not a pivot.
float pivotLow  = ta.pivotlow(pivotBarsInput, pivotBarsInput)
float pivotHigh = ta.pivothigh(pivotBarsInput, pivotBarsInput)

// Define the offset for the plot. Negative offset values plot on bars earlier than the current bar.
pivotOffset = -1 * pivotBarsInput
// Join the pivot values with plotted lines.
plot(pivotLow, "Pivot Low", color.fuchsia, offset = pivotOffset)
plot(pivotHigh, "Pivot High", color.teal, offset = pivotOffset)

// Place a circle on each pivot to emphasize the points being connected, offsetting it back to the pivot bar.
plot(pivotLow, "Pivot Low", color.fuchsia, 3, plot.style_circles, offset = pivotOffset)
plot(pivotHigh, "Pivot High", color.teal, 3, plot.style_circles, offset = pivotOffset)
```

Note that:
- The [ta.pivotlow()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivotlow) and [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivothigh) functions confirm pivot highs and lows only after a specified number of bars, so the script must offset the plotted lines by the same number of bars. Plot offsets cannot change during script execution.

## Using lines

[Line objects](https://www.tradingview.com/pine-script-docs/concepts/lines-and-boxes/#lines) provide more flexibility than plots. The [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function can plot a line, symbol, or area only at the bar on which the script is executing (or at a fixed offset from it). In contrast, line objects can be created on any bar. Similarly, whereas plots are fixed once the bar closes, line properties can be updated at any time.

The following example script demonstrates these advantages. Like the example script in the previous section, [Using plots](by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md), this script draws lines between pivot highs and lows. In this case, however, the pivot highs and lows are confirmed an unpredictable number of bars afterwards, so plots are completely unsuitable for drawing lines between them. Line drawings are suitable because scripts can offset lines an arbitrary and dynamic number of bars into the past. The script below also retroactively changes the color of drawn lines, which are initially white, depending on whether the next line of the same type slopes up or down. Such updates are not possible with plots.
