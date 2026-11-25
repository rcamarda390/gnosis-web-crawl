---
title: "Profiling and optimization: Optimizing loops (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Optimizing loops (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-34.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Optimizing loops (cont. 2).

## Optimizing loops (cont. 2)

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
    for item in data
        if na(item)
            continue
        int index = array.indexof(data, item)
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

## Optimizing loops (cont. 3)

After [profiling the script](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), we see it took about two seconds to execute 21,778 times. The code with the highest performance impact is the expression on line 37, which calls the filteredMA() function. Within the filteredMA() function's scope, the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop has the highest impact, with the index calculation in the loop's scope (line 22) contributing the most to the loop's runtime:

The above code demonstrates suboptimal usage of a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop, as we do not need to call [array.indexof()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.indexof) to retrieve the index in this case. The [array.indexof()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.indexof) function can be costly to call within a loop since it must search through the [array’s](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) contents and locate the corresponding element's index each time the script calls it.

To eliminate this costly call from our [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop, we can use the second form of the structure, which produces a tuple containing the index and the element's value on each iteration:

```
for [index, item] in data
```

In this version of the script, we removed the [array.indexof()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.indexof) call on line 22 since it is not necessary to achieve the intended result, and we changed the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to use the alternative form:
