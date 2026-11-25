---
title: "Profiling and optimization: Using built-ins (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Using built-ins (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-21.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Using built-ins (cont. 2).

## Using built-ins (cont. 2)

```
//@version=6
indicator("Using built-ins demo")

//@variable A user-defined function to calculate the highest `source` value over `length` bars.
pineHighest(float source, int length) =>
    float result = na
    if bar_index + 1 >= length
        result := source
        if length > 1
            for i = 1 to length - 1
                result := math.max(result, source[i])
    result

//@variable A faster user-defined function to calculate the highest `source` value over `length` bars.
//          This version only requires a loop when the highest value is removed from the window, the `length`
//          changes, or when the number of bars first becomes sufficient to calculate the result.
fasterPineHighest(float source, int length) =>
    var float result = na
    if source[length] == result or length != length[1] or bar_index + 1 == length
        result := source
        if length > 1
            for i = 1 to length - 1
                result := math.max(result, source[i])
    else
        result := math.max(result, source)
    result

plot(pineHighest(close, 20))
plot(fasterPineHighest(close, 20))
plot(ta.highest(close, 20))
```

The [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) over 20,735 script executions show the call to pineHighest() took the most time to execute, with a runtime of 57.9 milliseconds, about 69.3% of the script's total runtime. The fasterPineHighest() call performed much more efficiently, as it only took about 16.9 milliseconds, approximately 20.2% of the total runtime, to calculate the same values.

The most efficient by far, however, was the [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest) call, which only required 3.2 milliseconds (~3.8% of the total runtime) to execute across all the chart's data and compute the same values in this run:

## Using built-ins (cont. 3)

While these results effectively demonstrate that the built-in function outperforms our [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) with a small length argument of 20, it's crucial to consider that the calculations required by the functions will vary with the argument's value. Therefore, we can profile the code while using [different arguments](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) to gauge how its runtime scales.

Here, we changed the length argument in each function call from 20 to 200 and [profiled the script](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) again to observe the changes in performance. The time spent on the pineHighest() function in this run increased to about 0.6 seconds (~86% of the total runtime), and the time spent on the fasterPineHighest() function increased to about 75 milliseconds. The [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest) function, on the other hand, did not experience a substantial runtime change. It took about 5.8 milliseconds this time, only a couple of milliseconds more than the previous run.

In other words, while our [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) experienced significant runtime growth with a higher length argument in this run, the change in the built-in [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest) function's runtime was relatively marginal in this case, thus further emphasizing its performance benefits:
