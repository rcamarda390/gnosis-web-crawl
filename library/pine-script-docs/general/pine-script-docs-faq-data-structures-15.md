---
title: "Data structures: How can I debug arrays?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: How can I debug arrays?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-16.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: How can I debug arrays?.

## How can I debug arrays?

To debug arrays, scripts need to display the contents of the array at certain points in the script. Techniques that can display the contents of arrays include using plots, labels, tables, and Pine Logs.

For information about commonly encountered array-related errors, refer to the array [Error Handling](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section in the User Manual.

## Plotting

Using the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function to inspect the contents of an array can be helpful because this function can show numerical values on the script’s status line, the price scale, and the Data Window. It is also easy to review historical values.

Limitations of this approach include:
- Arrays must be of type [“float”](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [“int”](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- The number of plots used for debugging counts towards the [plot limit for a script](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md).
- Plot calls must be in the global scope and scripts cannot call them conditionally. Therefore, if the size of the array varies across bars, using this technique can be impractical.

Here we populate an array with the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) (OHLC) prices on each bar. The script retrieves all the elements of the array and plots them on the chart.

```
//@version=6
indicator("Plot array elements")
array<float> ohlc = array.from(open, high, low, close)
plot(ohlc.get(0), "Open",  color.red)
plot(ohlc.get(1), "High",  color.yellow)
plot(ohlc.get(2), "Low",   color.blue)
plot(ohlc.get(3), "Close", color.green)
```

## Using labels

Using [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) to display array values on certain bars is particularly useful for non-continuous data points or to view all elements of an array simultaneously. Scripts can create labels within any local scope, including [functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md). Scripts can also position drawings at any available chart location, irrespective of the current [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index). Unlike plots, labels can display the contents of a variety of array types, including boolean and string arrays.

Limitations of using labels include:
- Pine labels display only in the chart pane.
- Scripts can display only up to a [maximum number of labels](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md).

In the following example script, we monitor the close price at the last four moving average (MA) crosses in a queued array and use a label to display this array from a local scope whenever a cross occurs:

```
//@version=6
indicator("Array elements in a label", overlay = true)

var array<float> crossPrices = array.new<float>(4)

float fastMa = ta.ema(close, 9)
float slowMa = ta.ema(close, 21)

if ta.cross(fastMa, slowMa)
    crossPrices.push(close)
    crossPrices.shift()
    label.new(bar_index, high, str.tostring(crossPrices), textcolor = color.white)

plot(fastMa, "Fast MA", color.aqua)
plot(slowMa, "Slow MA", color.orange)
```

For more information, see the [Labels](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) page in the User Manual.
