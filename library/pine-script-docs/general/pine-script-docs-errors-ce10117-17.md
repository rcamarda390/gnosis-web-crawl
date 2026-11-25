---
title: "pine-script-docs errors--CE10117: Replacing custom code with built-ins"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Replacing custom code with built-ins."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-18.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Replacing custom code with built-ins.

## Replacing custom code with built-ins

Pine Script features many built-in functions and variables that help simplify code and streamline script creation. Each written call to a built-in function produces compiled tokens for only the function’s reference and the call’s arguments. Similarly, many built-in variables produce minimal tokens for referencing data calculated outside the script.

Sometimes, programmers create custom code that mirrors [built-ins](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) or yields equivalent results. Custom code implementations provide extra freedom to modify calculations as needed. However, they also typically contribute more tokens to a script’s IL translation. Therefore, if a script performs calculations that can be done with built-ins, replacing those calculations with built-ins can often help reduce a script’s compiled size.

TipIn many cases, using built-ins instead of custom code can also help improve a script’s runtime performance. See the [Using built-ins](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section of the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page to learn more.

The following example script computes a [weighted moving average](https://www.tradingview.com/support/solutions/43000594680/) of [hlc3](https://www.tradingview.com/pine-script-reference/v6/#var_hlc3) values over an input length, and it calculates the daily [volume-weighted average price](https://www.tradingview.com/support/solutions/43000502018/). The script uses custom functions to compute both values rather than using equivalent built-ins. All the code defined within those functions adds tokens to the script’s IL translation, thus increasing its size:

## Replacing custom code with built-ins (cont. 1)

```
//@version=6
indicator("Replacing custom code with built-ins demo", overlay = true)

//@variable The number of bars in the weighted moving average.
int lengthInput = input.int(20, "WMA length", 2)

//@function A custom function that calculates the weighted moving average of a series over a fixed length.
//          This function is equivalent to using `ta.wma()` with a consistent `length` argument.
wma(float source, simple int length) =>
    var float sum = 0.0
    var float numerator = 0.0
    var float denominator = 0.5 * length * (length + 1)
    sum += source - nz(source[length])
    numerator += length * source - nz(sum[1])
    bar_index < length ? na : numerator / denominator

//@function A custom function that calculates the daily volume-weighted average price.
//          This function produces the same result stored by the `ta.vwap` variable.
calcDailyVWAP() =>
    var float numerator = 0.0
    var float denominator = 0.0
    if timeframe.change("1D")
        numerator := 0.0
        denominator := 0.0
    numerator += hlc3 * volume
    denominator += volume
    numerator / denominator

//@variable The 20-bar weighted average of `hlc3` values.
float wmaSeries = wma(hlc3, 20)
//@variable The daily VWAP.
float vwapSeries = calcDailyVWAP()

// Plot both series on the chart.
plot(wmaSeries, "WMA", wmaSeries > vwapSeries ? color.green : color.red, 3)
plot(vwapSeries, "VWAP", color.orange)
```

Implementing custom functions for our script’s calculations is unnecessary. We can use the built-in [ta.wma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.wma) function to calculate the weighted moving average, and use the [ta.vwap](https://www.tradingview.com/pine-script-reference/v6/#var_ta.vwap) variable to retrieve the daily volume-weighted average price. The script version below implements these changes. This version computes the same results, is visibly shorter, and has a smaller compiled size:
