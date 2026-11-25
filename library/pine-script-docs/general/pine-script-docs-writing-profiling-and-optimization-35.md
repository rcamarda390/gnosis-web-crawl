---
title: "Profiling and optimization: Optimizing loops (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Optimizing loops (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-34.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-36.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Optimizing loops (cont. 6).

## Optimizing loops (cont. 6)

```
//@version=6
indicator("Loop-invariant code motion demo")

//@function Returns a feature scaled version of `this` array.
featureScale(array<float> this) =>
    array<float> result = array.new<float>()
    for item in this
        result.push((item - array.min(this)) / array.range(this))
    result

//@variable An array containing the most recent 100 `close` prices.
var array<float> prices = array.new<float>(100, close)
// Queue the `close` through the `prices` array.
prices.unshift(close)
prices.pop()

//@variable A feature scaled version of the `prices` array.
array<float> rescaled = featureScale(prices)

// Plot the difference between the first element and the average value in the `rescaled` array.
plot(rescaled.first() - rescaled.avg())
```

As we see below, the [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) for this script after 20,187 executions show it completed its run in about 3.3 seconds. The code with the highest impact on performance is the line containing the featureScale() function call, and the function's critical code is the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop block starting on line 7:

Upon examining the loop's calculations, we can see that the [array.min()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.min) and [array.range()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.range) calls on line 8 are loop-invariant, as they will always produce the same result across each iteration. We can make our loop much more efficient by assigning the results from these calls to variables outside its scope and referencing them as needed.

## Optimizing loops (cont. 7)

The featureScale() function in the script below assigns the [array.min()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.min) and [array.range()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.range) values to minValue and rangeValue variables before executing the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop. Inside the loop's local scope, it references the variables across its iterations rather than repetitively calling these array.*() functions:

```
//@version=6
indicator("Loop-invariant code motion demo")

//@function Returns a feature scaled version of `this` array.
featureScale(array<float> this) =>
    array<float> result = array.new<float>()
    float minValue      = array.min(this)
    float rangeValue    = array.range(this)
    for item in this
        result.push((item - minValue) / rangeValue)
    result

//@variable An array containing the most recent 100 `close` prices.
var array<float> prices = array.new<float>(100, close)
// Queue the `close` through the `prices` array.
prices.unshift(close)
prices.pop()

//@variable A feature scaled version of the `prices` array.
array<float> rescaled = featureScale(prices)

// Plot the difference between the first element and the average value in the `rescaled` array.
plot(rescaled.first() - rescaled.avg())
```

As we see from the script's [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), moving the loop-invariant calculations outside the loop leads to a substantial performance improvement. This time, the script completed its executions in only 289.3 milliseconds:
