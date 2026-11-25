---
title: "Visuals: How do I plot a line using start/stop criteria?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: How do I plot a line using start/stop criteria?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-6.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: How do I plot a line using start/stop criteria?.

## How do I plot a line using start/stop criteria?

To plot a line based on start and stop criteria, consider the following structured approach:
1. Define start and stop conditions.
1. Control variables for when and where to plot.
1. Choose a plotting style. Use [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) for either the series or color parameter of the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function. See the section [How can I plot a line with gaps?](by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md) above for examples.
1. Optionally, use debug. For example, plot logical states using the [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) function.

In the following example script, the start condition is the detection of a new pivot. The start condition turns on the doPlot Boolean flag that controls when to plot, and captures the value to plot in the savedValue “float” variable. The stop condition is price closing above the pivot level. The script uses a bar timer as an extra stop condition. Either stop condition turns off the flag and resets the plot value to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). The script plots debug characters for all logical conditions.

## How do I plot a line using start/stop criteria? (cont. 1)

```
//@version=6
indicator("Starting and stopping a plot", overlay = true)

// Set the maximum number of bars for a line.
int  expiryBarsInput = input.int(50, "Maximum bars to plot line", minval = 0)

var bool  doPlot     = false  //  Whether to plot the line.
var float savedValue = na     //  The value to plot.
var int   timerStart = na     //  The bar on which the line started.

// Define conditions for the start and end of the line plot.
bool  startCondition  = not na(ta.pivothigh(close, 5, 2))
bool  closeAboveLevel = ta.crossover(close, savedValue)
bool  hasExpired      = not (bar_index < timerStart + expiryBarsInput)
bool  stopCondition   = closeAboveLevel or hasExpired

float atr = ta.atr(14)

if startCondition and not doPlot   //  If this is the start of a *new* plot,
    savedValue := high + (atr /2)  //  set the value to plot,
    timerStart := bar_index        //  and start the timer.

// Start, stop, or persist the state that controls the plot.
doPlot := startCondition ? true : stopCondition ? false : doPlot

// Plot the line if `doPlot` is true.
plot(doPlot ? savedValue : na, "Saved Value", color.white, style = plot.style_linebr)

// Debug: Plot the logical events.
plotchar(startCondition,  "startCondition",  "►", location.abovebar, color.green, size = size.tiny)
plotchar(closeAboveLevel, "closeAboveLevel", "◄", location.belowbar, color.red,   size = size.tiny)
plotchar(hasExpired,      "hasExpired",      "✕", location.abovebar, color.gray,  size = size.tiny)
```

Note that:
- The order in which scripts turn conditions on and off is important when dealing with persistent states, both in terms of the order in the script and within ternary conditions.

## How can I plot a support or trend line?

Support is a horizontal zone on a chart where analysts consider that a declining price is likely to turn upwards. Conversely, resistance is a horizontal area from which a rising price is likely to turn downwards. Trend lines are usually diagonal lines that function as support or resistance.

Different analysts – and different Pine scripts – understand and implement support, resistance, and trend lines differently. In the sections below, we provide some simple examples.

## Plotting support and resistance

The following example script tracks levels of support and resistance until price action breaks them. The script uses the ta.pivot*() built-in functions to detect pivot highs and lows, then draws horizontal lines from these points. This script visualizes lows as support (green lines) and highs as resistance (red lines) for simplicity. If the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) of a bar crosses a line, the script stops extending that line:
