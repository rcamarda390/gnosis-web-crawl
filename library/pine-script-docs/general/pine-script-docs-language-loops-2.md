---
title: "Loops: When loops are unnecessary (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: When loops are unnecessary (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-3.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: When loops are unnecessary (cont. 1).

## When loops are unnecessary (cont. 1)

```
//@version=6
indicator("Unnecessary loops demo", overlay = true)

//@variable The number of bars in the calculation window.
int lengthInput = input.int(defval = 20, title = "Length")

//@variable The sum of `close` values over `lengthInput` bars.
float closeSum = 0

// Loop over the most recent `lengthInput` bars, adding each bar's `close` to the `closeSum`.
for i = 0 to lengthInput - 1
    closeSum += close[i]

//@variable The average `close` value over `lengthInput` bars.
float avgClose = closeSum / lengthInput

// Plot the `avgClose`.
plot(avgClose, "Average close", color.orange, 2)
```

Using a [for](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loop is an unnecessary, inefficient way to accomplish tasks like this in Pine. There are several ways to utilize the [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and the available built-ins to eliminate this loop. Below, we replaced these calculations with a simple call to the [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) function. This code is shorter, and it achieves the same result much more efficiently:

```
//@version=6
indicator("Unnecessary loops corrected demo", overlay = true)

//@variable The number of bars in the calculation window.
int lengthInput = input.int(defval = 20, title = "Length")

//@variable The average `close` value over `lengthInput` bars.
float avgClose = ta.sma(close, lengthInput)

// Plot the `avgClose`.
plot(avgClose, "Average close", color.blue, 2)
```

Note that:
- Users can see the substantial difference in efficiency between these two example scripts by analyzing their performance with the [Pine Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md).

## When loops are necessary

Although Pine’s [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), and available [built-ins](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) often eliminate the need for loops in many cases, not all iterative tasks have loop-free alternatives. Loops are necessary for several types of tasks, including:
- Iterating through or manipulating [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) ([arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md))
- Performing calculations that one cannot accomplish with loop-free expressions or the available built-ins
- Looking back through history to analyze past bars with a reference value only available on the current bar

For example, a loop is necessary to identify which past bars’ [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) values are above the current bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) because the current value is not obtainable during a script’s executions on previous bars. The script can only access the current bar’s value while it executes on that bar, and it must look back through the historical series during that execution to compare the previous values.
