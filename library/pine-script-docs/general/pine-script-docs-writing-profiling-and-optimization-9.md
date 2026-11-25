---
title: "Profiling and optimization: Interpreting profiled results (cont. 12)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Interpreting profiled results (cont. 12)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-10.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Interpreting profiled results (cont. 12).

## Interpreting profiled results (cont. 12)

If this script were to plot the [array.size()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.size) value directly in addition to the requested daily value, it would then require the creation of two [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) (one for each context) and the execution of [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) across both the chart's data and the data from the daily timeframe. As such, the declaration on line 5 will execute twice, and the results on line 8 will reflect the time and executions accumulated from evaluating the [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) call across both separate datasets:

```
//@version=6
indicator("When requesting other contexts demo")

//@variable An array containing the `close` value from every available price update.
varip array<float> pricesArray = array.new<float>()

// Push a new `close` value into the `pricesArray` on each update.
array.push(pricesArray, close)

// Plot the size of the `pricesArray` from the daily timeframe and the chart's context.
// Including both in the outputs requires executing line 5 and line 8 across BOTH datasets.
plot(request.security(syminfo.tickerid, "1D", array.size(pricesArray)), "Total number of daily price updates")
plot(array.size(pricesArray), "Total number of chart price updates")
```

## Interpreting profiled results (cont. 13)

It's important to note that when a script calls a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) that contains request.*() calls in its local scope, the script's translated form extracts the request.*() calls outside the scope and encapsulates the expressions they depend on within separate functions. When the script executes, it evaluates the required request.*() calls first, then passes the requested data to a modified form of the [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md).

Since the translated script executes a [user-defined function’s](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) data requests separately before evaluating non-requested calculations in its local scope, the Profiler's results for lines containing calls to the function will not include the time spent on its request.*() calls or their required expressions.

As an example, the following script contains a user-defined getCompositeAvg() function with a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call that requests the [math.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.avg) of 10 [ta.wma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.wma) calls with different length arguments from a specified symbol. The script uses the function to request the average result using a [Heikin Ashi](by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data.md) ticker ID:
