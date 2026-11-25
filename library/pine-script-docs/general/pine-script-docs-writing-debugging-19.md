---
title: "Debugging: Plotting and coloring conditions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Plotting and coloring conditions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-20.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Plotting and coloring conditions.

## Plotting and coloring conditions

Programmers can inspect a script’s conditions (“bool” values) with the plot*(), [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor), and [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) functions in several ways, including:
- Using the “bool” condition as the series argument in a [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) or [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) call. The call creates a shape/character with specified text on the chart when the condition is true, and it shows a numeric text representation of the condition in the status line and Data Window (1 for true and 0 for false).
- Creating a logical expression that returns different “int” or “float” values for the condition’s true and false states, then using the result as the series argument in a plot*() call. When using [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) or [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), note that these functions show visuals on the chart only when the series value is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) or 0.
- Creating a logical expression that returns different “color” values based on the condition’s true or false state, then using the result to color the chart with [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) or [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor), or to color a plot or fill.

## Plotting and coloring conditions (cont. 1)

The following example uses the above methods to debug a simple condition. The script calculates an RSI with an input length and defines a crossBelow condition that is true when the RSI crosses 30. It uses [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), and [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) calls to visualize the crossBelow condition in different ways:

```
//@version=6
indicator("Plotting and coloring conditions demo")

//@variable The length of the RSI.
int lengthInput = input.int(14, "Length", 1)

//@variable The calculated RSI value.
float rsi = ta.rsi(close, lengthInput)

//@variable Is `true` when the `rsi` crosses below 30, `false` otherwise.
bool crossBelow = ta.crossunder(rsi, 30.0)

// Plot the `rsi`.
plot(rsi, "RSI", color.rgb(136, 76, 146), linewidth = 3)

// Plot a circle near the top of the pane when `crossBelow` is `true`.
// The status line and Data Window show 1 when the condition is `true` and 0 when it is `false`.
plotshape(crossBelow, "plotshape debug", shape.circle, location.top, color.red, size = size.small)

// Plot the `⤰` character at the `rsi` value when `crossBelow` is `true`.
// The status line and Data Window show the `rsi` value when the condition is `true` and `na` when it is `false`.
plotchar(crossBelow ? rsi : na, "plotchar debug", "⤰", location.absolute, color.maroon, size = size.normal)

// Highlight the background when `crossBelow` is `true`. Does not add information to the status line or Data Window.
bgcolor(crossBelow ? color.new(color.red, 60) : na, title = "bgcolor debug")
```
