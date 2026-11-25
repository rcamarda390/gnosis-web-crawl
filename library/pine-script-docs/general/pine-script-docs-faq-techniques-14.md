---
title: "Techniques: How can I find the maximum value in a set of events? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I find the maximum value in a set of events? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-15.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I find the maximum value in a set of events? (cont. 1).

## How can I find the maximum value in a set of events? (cont. 1)

```
//@version=6
indicator("Max pivot demo", "", true)
// Create inputs to specify the pivot legs and the number of last pivots to keep to compare.
int pivotLengthInput = input.int(5, "Pivot length", minval = 1)
int numPivotsInput   = input.int(3, "Number of pivots to check")
// Initialize an array with a size based on the number of recent pivots to evaluate.
var array<float> pivotsArray = array.new<float>(numPivotsInput)
// Find the pivot value and set up a condition to verify if a value has been found.
float ph = ta.pivothigh(pivotLengthInput, pivotLengthInput)
bool newPH = not na(ph)
// When a new pivot is found, add it to the array and discard the oldest value.
if newPH
    pivotsArray.push(ph)
    pivotsArray.shift()
// Display the max value from the array on the chart, along with markers indicating the positions and detection times of the pivot highs.
plot(pivotsArray.max())
plotchar(newPH, "newPH", "•", location.abovebar, offset = - pivotLengthInput)
plotchar(newPH, "newPH", "▲", location.top)
```

## How can I display plot values in the chart’s scale?

To display the names and values of plots from an indicator in the chart’s scale, right-click on the chart to open the chart “Settings” menu. In the “Scales and lines” tab, select “Name” and “Value” from the “Indicators and financials” drop-down menu.

## How can I reset a sum on a condition?

To sum a series of values, initialize a persistent variable by using the [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) keyword to the track the sum. Then use a logical test to reset the values when a condition occurs.

In the following example script, we initialize a persistent variable called cumulativeVolume to track the sum of the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume). Then we reset it to zero on a Moving Average Convergence/Divergence (MACD) cross up or down.

We plot the cumulative [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) on the chart, as well as arrows to show the MACD crosses.

```
//@version=6
indicator("Reset sum on condition example", overlay = false)
const color TEAL = color.new(color.teal, 50)
const color RED  = color.new(color.red,  50)
[macdLine, signalLine, _] = ta.macd(close, 12, 26, 9)
bool crossUp = ta.crossover(macdLine,  signalLine)
bool crossDn = ta.crossunder(macdLine, signalLine)
bool doReset = crossUp or crossDn
var float cumulativeVolume = na
cumulativeVolume += volume  // On every bar, we sum the volume.
cumulativeVolume := doReset ? 0. : cumulativeVolume  // But when we get a cross, we reset it to zero.
plot(cumulativeVolume, "Cumulative volume", close >= open ? TEAL : RED, 1, plot.style_columns)
plotshape(crossUp, "crossDn", shape.arrowup,   location.top, color.lime)
plotshape(crossDn, "crossUp", shape.arrowdown, location.top, color.fuchsia)
```

Note that:
- In the [ta.macd()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.macd) function call, we only require two of the three values returned in the [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). To avoid unnecessary variable declarations, we assign the third tuple value to an underscore. Here, [the underscore acts like a dummy variable](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md).
