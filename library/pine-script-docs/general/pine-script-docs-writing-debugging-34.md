---
title: "Debugging: Debugging collections (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Debugging collections (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-33.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-35.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Debugging collections (cont. 1).

## Debugging collections (cont. 1)

The following script calls [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) to retrieve a “float” [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices for each lower-timeframe bar within the current chart bar, which it uses to calculate an average intrabar price. Then, it calculates the ratio of the difference between the bar’s price and the intrabar average to the bar’s total range. The script plots the resulting ratio and its EMA in a separate pane:

```
//@version=6
indicator("Displaying collection strings demo")

//@variable The length of the EMA.
int lengthInput = input.int(20, "EMA length", 1)

//@variable An array of `close` prices requested for the chart's symbol at the 1-minute timeframe.
array<float> intrabarPrices = request.security_lower_tf("", "1", close)

//@variable The average `close` price of the intrabars within the current chart bar.
float avgPrice = intrabarPrices.avg()
//@variable The bar's total range.
float barRange = high - low

//@variable The difference between `close` and `avgPrice`, normalized by the `barRange`.
float ratio = (close - avgPrice) / barRange
//@variable The EMA of the `ratio`.
float smoothed = ta.ema(ratio, lengthInput)

// Plot the `ratio` series as conditionally-colored columns.
plot(ratio, "", ratio > 0 ? color.teal : color.maroon, 1, plot.style_columns)
// Display the `smoothed` series as a translucent orange area plot.
plot(smoothed, "", color.new(color.orange, 40), 1, plot.style_area)
```

To verify the ratio’s calculations, we can inspect the data stored in the intrabarPrices array by converting it to a “string” value and displaying the result for each bar.

## Debugging collections (cont. 2)

The script version below declares a debugText variable that holds a [formatted string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) representing the intrabarPrices array, the array’s size, and the avgPrice value. The script calls the log.*() functions to display the debugText value for each bar in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane:

```
//@version=6
indicator("Displaying collection strings demo")

//@variable The length of the EMA.
int lengthInput = input.int(20, "EMA length", 1)

//@variable An array of `close` prices requested for the chart's symbol at the 1-minute timeframe.
array<float> intrabarPrices = request.security_lower_tf("", "1", close)

//@variable The average `close` price of the intrabars within the current chart bar.
float avgPrice = intrabarPrices.avg()
//@variable The bar's total range.
float barRange = high - low

//@variable The difference between `close` and `avgPrice`, normalized by the `barRange`.
float ratio = (close - avgPrice) / barRange
//@variable The EMA of the `ratio`.
float smoothed = ta.ema(ratio, lengthInput)

// Plot the `ratio` series as conditionally-colored columns.
plot(ratio, "", ratio > 0 ? color.teal : color.maroon, 1, plot.style_columns)
// Display the `smoothed` series as a translucent orange area plot.
plot(smoothed, "", color.new(color.orange, 40), 1, plot.style_area)

//@variable A "string" representation of `intrabarPrices`, `intrabarPrices.size()`, and the `avgPrice`.
string debugText = str.format(
     "\nintrabarPrices: {0}\nsize: {1}\navgPrice: {2,number,#.#####}",
     str.tostring(intrabarPrices), intrabarPrices.size(), avgPrice
 )

// Log the `debugText` with the "info" or "warning" level, depending on whether the bar is confirmed.
switch
    barstate.isconfirmed => log.info(debugText)
    =>                      log.warning(debugText)
```
