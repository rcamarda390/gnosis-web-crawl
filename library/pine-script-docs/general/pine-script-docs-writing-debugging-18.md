---
title: "Debugging: Plotting numbers (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Plotting numbers (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-19.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Plotting numbers (cont. 4).

## Plotting numbers (cont. 4)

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

// Create debug plots for the `weight`, `numerator`, and `denominator`.
plot(weight,      "weight",      color.purple)
plot(numerator,   "numerator",   color.teal)
plot(denominator, "denominator", color.maroon)
```

We can change the display argument in each debug [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call to view all the calculated values while preserving the chart’s scale. Below, we set the argument to display.all - display.pane, meaning all the debug plots show information in all locations except the chart pane. Now, we can visualize how the calculated values affect each bar’s average result without distorting the scale:

## Plotting numbers (cont. 5)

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

//@variable The display locations of all debug plots.
debugLocations = display.all - display.pane
// Create debug plots for the `weight`, `numerator`, and `denominator`.
plot(weight,      "weight",      color.purple, display = debugLocations)
plot(numerator,   "numerator",   color.teal,   display = debugLocations)
plot(denominator, "denominator", color.maroon, display = debugLocations)
```

Note that:
- The display.* constants support addition and subtraction operations for customized display settings. This script uses subtraction to remove [display.pane](https://www.tradingview.com/pine-script-reference/v6/#const_display.pane) from the output locations allowed by [display.all](https://www.tradingview.com/pine-script-reference/v6/#const_display.all). Operations that remove valid display constants more than once do not cause errors. For instance, this script produces the same outputs if it subtracts [display.pane](https://www.tradingview.com/pine-script-reference/v6/#const_display.pane) once, twice, or more times in the debugLocations expression.
