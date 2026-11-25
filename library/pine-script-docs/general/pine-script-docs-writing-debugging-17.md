---
title: "Debugging: Plotting numbers (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Plotting numbers (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-18.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Plotting numbers (cont. 2).

## Plotting numbers (cont. 2)

Note that:
- The numbers in the script’s status line and the Data Window represent the values plotted on the bar at the mouse pointer’s location. When the pointer is not on the chart, these numbers represent the latest bar’s data.
- The labels in the price scale show the latest non-na values available in the plotted series up to the last visible bar. If a plotted series does not have a non-na value at any point before that bar, the price scale does not show a label for it.

TipWhen debugging numbers, it is crucial to consider the decimal precision (i.e., number of fractional digits) required to inspect them effectively. Programmers can set the precision for a script’s plots using the precision parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), or plot*() functions. Alternatively, users can change the precision from the “Precision” field in the script’s “Settings” menu or the chart’s settings. Note that when a plot*() function includes a precision argument, it uses that value to determine the output’s decimal precision, ignoring the script’s global precision setting.

#### Plotting without affecting the scale

Debugging multiple numeric series by plotting them on the chart can make the results hard to read if the plots affect the price scale, especially if each plotted series has a significantly different value range. Programmers can specify a plot’s display locations to avoid distorting the scale by passing a display.* constant or expression to the display parameter of the plot*() call.

Let’s look at a simple example that calculates a few numeric series with different ranges. This script calculates a weighted moving average with custom weights and plots the result on the chart:

## Plotting numbers (cont. 3)

```
//@version=6
indicator("Plotting without affecting the scale demo", "Weighted average", true, precision = 5)

//@variable The number of bars in the average.
int lengthInput = input.int(20, "Length", 1)

//@variable The weight applied to the price on each bar.
float weight = math.pow(close - open, 2)

//@variable The numerator of the average.
float numerator = math.sum(weight * close, lengthInput)
//@variable The denominator of the average.
float denominator = math.sum(weight, lengthInput)

//@variable The weighted average over `lengthInput` bars.
float average = numerator / denominator

// Plot the `average`.
plot(average, "Weighted average", linewidth = 3)
```

Note that:
- This script includes precision = 5 in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement, which specifies that it plots numbers with five fractional digits instead of using the chart’s default precision setting.

Suppose we want to inspect all the values in the average calculation using plots. If we use plot*() functions with the default display argument ([display.all](https://www.tradingview.com/pine-script-reference/v6/#const_display.all)), the plotted results appear in all possible locations, including the chart pane. Unlike the example script from the [Plotting numbers](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section, this script’s visuals become hard to read in the pane because each plot has a significantly different range:
