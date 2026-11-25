---
title: "Other timeframes and data: Dynamic requests (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Dynamic requests (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-12.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Dynamic requests (cont. 4).

## Dynamic requests (cont. 4)

When scripts do not allow dynamic requests, all request.*() calls execute once on every bar or realtime tick, which prevents their use within most local scopes. The only exception is for request.*() calls in the scopes of non-exported [functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), because the Pine Script compiler extracts such calls into the global scope during translation.

Scripts that allow dynamic requests do not restrict the execution of request.*() calls to the global scope. They can call request.*() functions directly within the scopes of [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) and [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), meaning that each request.*() instance in the code can activate zero, one, or several times on each script execution.

The following example uses a single [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) instance within a loop to request data from multiple forex data feeds. The script declares an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of symbols on the first chart bar, which it iterates through on all bars using a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop. Each loop iteration calls [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to retrieve the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) value for one of the symbols and pushes the result into the requestedData array. After the loop terminates, the script calculates the average, maximum, and minimum values from the requestedData array using built-in [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), then plots the results on the chart:

## Dynamic requests (cont. 5)

```
//@version=6
indicator("In local scopes demo", format = format.volume)

//@variable An array of "string" values representing different symbols to request.
var array<string> symbols = array.from(
     "EURUSD", "USDJPY", "GBPUSD", "AUDUSD", "USDCAD", "USDCHF", "NZDUSD", "EURJPY", "GBPJPY", "EURGBP"
 )

//@variable An array containing the data retrieved for each requested symbol.
array<float> requestedData = array.new<float>()

// Retrieve `volume` data for each symbol in the `symbols` array and push the results into the `requestedData` array.
for symbol in symbols
    float data = request.security("OANDA:" + symbol, timeframe.period, volume)
    requestedData.push(data)

// Calculate the average, maximum, and minimum tick volume in the `requestedData`.
float avgVolume = requestedData.avg()
float maxVolume = requestedData.max()
float minVolume = requestedData.min()

// Plot the `avgVolume`, `maxVolume`, and `minVolume`.
plot(avgVolume, "Average volume", color.gray,   3)
plot(maxVolume, "Highest volume", color.teal,   3)
plot(minVolume, "Lowest volume",  color.maroon, 3)
```

Notice that the expression argument in the above example ([volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume)) is loop-invariant, i.e., it does not change on any loop iteration. When using request.*() calls within a loop, all parameters defining parts of the requested context can accept arguments that depend on variables from the loop’s header or mutable variables that change within the loop’s local scope. However, a request.*() call’s evaluated expression cannot depend on the values of those variables.
