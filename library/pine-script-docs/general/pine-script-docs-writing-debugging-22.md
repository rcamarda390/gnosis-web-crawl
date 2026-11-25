---
title: "Debugging: Plotting and coloring conditions (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Plotting and coloring conditions (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-23.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Plotting and coloring conditions (cont. 6).

## Plotting and coloring conditions (cont. 6)

```
//@version=6
indicator("Plotting and coloring compound conditions demo")

//@variable The length of the RSI and median RSI calculations.
int lengthInput = input.int(14, "Length", 2)

//@variable The RSI over `lengthInput` bars.
float rsi = ta.rsi(close, lengthInput)
//@variable The median of the `rsi` over `lengthInput` bars.
float median = ta.median(rsi, lengthInput)

//@variable Condition #1: Is `true` when the 1-bar `rsi` change switches from 1 to -1.
bool changeNegative = ta.change(math.sign(ta.change(rsi))) == -2
//@variable Condition #2: Is `true` when the previous bar's `rsi` is greater than 70.
bool prevAbove70 = rsi[1] > 70.0
//@variable Condition #3: Is `true` when the current `close` is lower than the previous bar's `open`.
bool closeBelow = close < open[1]
//@variable Condition #4: Is `true` when the `rsi` is between 60 and 70.
bool betweenLevels = bool(math.max(70.0 - rsi, 0.0) * math.max(rsi - 60.0, 0.0))
//@variable Condition #5: Is `true` when the `rsi` is above the `median`.
bool aboveMedian = rsi > median

//@variable Is `true` when the first condition occurs alongside conditions 2 and 3 or 4 and 5.
bool compundCondition = changeNegative and ((prevAbove70 and closeBelow) or (betweenLevels and aboveMedian))

//Plot the `rsi` and the `median`.
plot(rsi, "RSI", color.teal, 3)
plot(median, "RSI Median", color.gray, 2)

// Highlight the background red when the `compundCondition` occurs.
bgcolor(compundCondition ? color.new(color.red, 60) : na, title = "compundCondition")

// Use `plotshape()` to show `compundCondition` values in the status line and Data Window.
plotshape(
     compundCondition, "compundCondition (1 and (2 and 3) or (4 and 5))",
     color = chart.fg_color, display = display.all - display.pane
 )

// Plot characters on the chart and numbers in the status line and Data Window when conditions 1-5 occur.
plotchar(changeNegative, "changeNegative (1)", "", location.top, text = "1",         textcolor = chart.fg_color)
plotchar(prevAbove70,    "prevAbove70 (2)",    "", location.top, text = "\n2",       textcolor = chart.fg_color)
plotchar(closeBelow,     "closeBelow (3)",     "", location.top, text = "\n\n3",     textcolor = chart.fg_color)
plotchar(betweenLevels,  "betweenLevels (4)",  "", location.top, text = "\n\n\n4",   textcolor = chart.fg_color)
plotchar(aboveMedian,    "aboveMedian (5)",    "", location.top, text = "\n\n\n\n5", textcolor = chart.fg_color)
```

## Plotting and coloring conditions (cont. 7)

Note that:
- The char argument of each [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) call is an empty string, meaning the function displays its text value without a character above it.
- Because each [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) call outputs results at the same relative location (location.top), we included different numbers of leading \n sequences in the text arguments to move the displayed numerals down and ensure they do not overlap.
- The title argument of each [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) call contains the condition number to distinguish it in the Data Window.
- The [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) call’s title describes the compound condition’s structure in the Data Window.

To learn more about the [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) and [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) functions and how their outputs differ from [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), refer to the [Text and shapes](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) page.

## Tips and techniques

The following sections explain several additional tips and helpful techniques for effective Pine Script debugging.
