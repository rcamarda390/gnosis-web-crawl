---
title: "Profiling and optimization: Optimizing loops (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Optimizing loops (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-33.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-35.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Optimizing loops (cont. 4).

## Optimizing loops (cont. 4)

```
//@version=6
indicator("Reducing loop calculations demo", overlay = true)

//@function Calculates a moving average of up to `length` unique `source` values filtered by a `mask` array.
filteredMA(float source, int length, array<bool> mask) =>
    // Raise a runtime error if the size of the `mask` doesn't equal the `length`.
    if mask.size() != length
        runtime.error("The size of the `mask` array used in the `filteredMA()` call must match the `length`.")
    //@variable An array containing `length` unique `source` values.
    var array<float> data = array.new<float>(length)
    // Queue unique `source` values into the `data` array.
    if not data.includes(source)
        data.push(source)
        data.shift()
    // The numerator and denominator of the average.
    float numerator   = 0.0
    float denominator = 0.0
    // Loop to calculate sums.
    for [index, item] in data
        if na(item)
            continue
        if mask.get(index)
            numerator   += item
            denominator += 1.0
    // Return the average, or the last non-`na` average value if the current value is `na`.
    fixnan(numerator / denominator)

//@variable An array of 100 pseudorandom "bool" values.
var array<bool> randMask = array.new<bool>(100, true)
// Push the first element from `randMask` to the end and queue a new pseudorandom value.
randMask.push(randMask.shift())
randMask.push(math.random(seed = 12345) < 0.5)
randMask.shift()

// Plot the `filteredMA()` of up to 100 unique `close` values filtered by the `randMask`.
plot(filteredMA(close, 100, randMask))
```

## Optimizing loops (cont. 5)

With this simple change, our loop is much more efficient, as it no longer needs to redundantly search through the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) on each iteration to keep track of the index. The [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) from this script run show that it took only 0.6 seconds to complete its executions, a significant improvement over the previous version's result:

#### Loop-invariant code motion

Loop-invariant code is any code region within a [loop’s](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) scope that produces an unchanging result on each iteration. When a script's [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) contain loop-invariant code, it can substantially impact performance in some cases due to excessive, unnecessary calculations.

Programmers can optimize a loop with invariant code by moving the unchanging calculations outside the loop's scope so the script only needs to evaluate them once per execution rather than repetitively.

The following example contains a featureScale() function that creates a rescaled version of an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array). Within the function's [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop, it scales each element by calculating its distance from the [array.min()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.min) and dividing the value by the [array.range()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.range). The script uses this function to create a rescaled version of a prices array, then [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the difference between the array’s [array.first()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.first) and [array.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.avg) method call results on the chart:
