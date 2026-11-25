---
title: "Profiling and optimization: Eliminating loops"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Eliminating loops."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-31.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Eliminating loops.

## Eliminating loops

[Loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) allow Pine scripts to perform iterative calculations on each execution. Each time a loop activates, its local code may execute several times, often leading to a substantial increase in resource usage.

Pine loops are necessary for some calculations, such as manipulating elements within [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or looking backward through a dataset's history to calculate values only obtainable on the current bar. However, in many other cases, programmers use loops when they don't need to, leading to suboptimal runtime performance. In such cases, one may eliminate unnecessary loops in any of the following ways, depending on what their calculations entail:
- Identifying simplified, loop-free expressions that achieve the same result without iteration
- Replacing a loop with optimized [built-ins](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) where possible
- Distributing a loop's iterations across bars when feasible rather than evaluating them all at once

This simple example contains an avgDifference() function that calculates the average difference between the current bar's source value and all the values from length previous bars. The script calls this function to calculate the average difference between the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price and lengthInput previous prices, then it [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the result on the chart:

```
//@version=6
indicator("Eliminating loops demo")

//@variable The number of bars in the calculation.
int lengthInput = input.int(20, "Length", 1)

//@function Calculates the average difference between the current `source` and `length` previous `source` values.
avgDifference(float source, int length) =>
    float diffSum = 0.0
    for i = 1 to length
        diffSum += source - source[i]
    diffSum / length

plot(avgDifference(close, lengthInput))
```

## Eliminating loops (cont. 1)

After inspecting the script's [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) with the default settings, we see that it took about 64 milliseconds to execute 20,157 times:

Since we use the lengthInput as the length argument in the avgDifference() call and that argument controls how many times the loop inside the function must iterate, our script's runtime will grow with the lengthInput value. Here, we set the input's value to 2000 in the script's settings. This time, the script completed its executions in about 3.8 seconds:

As we see from these results, the avgDifference() function can be costly to call, depending on the specified lengthInput value, due to its [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that executes on each bar. However, [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) are not necessary to achieve the output. To understand why, let's take a closer look at the loop's calculations. We can represent them with the following expression:

```
(source - source[1]) + (source - source[2]) + ... + (source - source[length])
```

Notice that it adds the current source value length times. These iterative additions are not necessary. We can simplify that part of the expression to source * length, which reduces it to the following:

```
source * length - source[1] - source[2] - ... - source[length]
```

or equivalently:

```
source * length - (source[1] + source[2] + ... + source[length])
```

After simplifying and rearranging this representation of the loop’s calculations, we see that we can compute the result in a simpler way and eliminate the loop by subtracting the previous bar’s rolling sum ([math.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.sum)) of source values from the source * length value, i.e.:

```
source * length - math.sum(source, length)[1]
```
