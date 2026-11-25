---
title: "Profiling and optimization: Interpreting profiled results (cont. 10)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Interpreting profiled results (cont. 10)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-9.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Interpreting profiled results (cont. 10).

## Interpreting profiled results (cont. 10)

Let's look at a simple example. This initial script only uses the chart's data for its calculations. It declares a pricesArray variable with the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword, meaning the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) assigned to it persists across the data's history and all available realtime ticks. On each execution, the script calls [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) to push a new [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value into the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array), and it [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the array’s size.

After profiling the script across all the bars on an intraday chart, we see that the number of elements in the pricesArray corresponds to the number of executions the Profiler shows for the [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) call on line 8:

```
//@version=6
indicator("When requesting other contexts demo")

//@variable An array containing the `close` value from every available price update.
varip array<float> pricesArray = array.new<float>()

// Push a new `close` value into the `pricesArray` on each update.
array.push(pricesArray, close)

// Plot the size of the `pricesArray`.
plot(array.size(pricesArray), "Total number of chart price updates")
```

Now, let's try evaluating the size of the pricesArray from another context instead of using the chart's data. Below, we've added a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call with [array.size(pricesArray)](https://www.tradingview.com/pine-script-reference/v6/#fun_array.size) as its expression argument to retrieve the value calculated on the “1D” timeframe and plotted that result instead.

## Interpreting profiled results (cont. 11)

In this case, the number of executions the Profiler shows on line 8 still corresponds to the number of elements in the pricesArray. However, it did not execute the same number of times since the script did not require the chart's data in the calculations. It only needed to initialize the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) and evaluate [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) across all the requested daily data, which has a different number of price updates than our current intraday chart:

```
//@version=6
indicator("When requesting other contexts demo")

//@variable An array containing the `close` value from every available price update.
varip array<float> pricesArray = array.new<float>()

// Push a new `close` value into the `pricesArray` on each update.
array.push(pricesArray, close)

// Plot the size of the `pricesArray` requested from the daily timeframe.
plot(request.security(syminfo.tickerid, "1D", array.size(pricesArray)), "Total number of daily price updates")
```

Note that:
- The requested EOD data in this example had fewer data points than our intraday chart, so the [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) call required fewer executions in this case. However, EOD feeds do not have history limitations, meaning it's also possible for requested HTF data to span more bars than a user's chart, depending on the timeframe, the data provider, and the user's [plan](https://www.tradingview.com/pricing/).
