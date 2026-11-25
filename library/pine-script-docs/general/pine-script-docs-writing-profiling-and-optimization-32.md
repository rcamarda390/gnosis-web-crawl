---
title: "Profiling and optimization: Optimizing loops"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Optimizing loops."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-31.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-33.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Optimizing loops.

## Optimizing loops

Although Pine's [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and the available built-ins often eliminate the need for [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) in many cases, there are still instances where a script will require [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) for some types of tasks, including:
- Manipulating [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or executing calculations over a collection's elements when the available built-ins will not suffice
- Performing calculations across historical bars that one cannot achieve with simplified loop-free expressions or optimized built-ins
- Calculating values that are only obtainable through iteration

When a script uses [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) that a programmer cannot [eliminate](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), there are [several techniques](https://en.wikipedia.org/wiki/Loop_optimization) one can use to reduce their performance impact. This section explains two of the most common, useful techniques that can help improve a required loop's efficiency.

TipBefore identifying ways to optimize a loop, we recommend searching for ways to [eliminate](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) it first. If no solution exists that makes the loop unnecessary, then proceed with attempting to reduce its overhead.

#### Reducing loop calculations

The code executed within a [loop’s](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) local scope can have a multiplicative impact on its overall runtime, as each time a loop statement executes, it will typically trigger several iterations of the local code. Therefore, programmers should strive to keep a loop's calculations as simple as possible by eliminating unnecessary structures, function calls, and operations to minimize the performance impact, especially when the script must evaluate its loops numerous times throughout all its executions.

## Optimizing loops (cont. 1)

For example, this script contains a filteredMA() function that calculates a moving average of up to length unique source values, depending on the true elements in a specified mask [array](https://www.tradingview.com/pine-script-reference/v6/#type_array). The function queues the unique source values into a data [array](https://www.tradingview.com/pine-script-reference/v6/#type_array), uses a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to iterate over the data and calculate the numerator and denominator sums, then returns the ratio of those sums. Within the loop, it only adds values to the sums when the data element is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) and the mask element at the index is true. The script utilizes this [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) to calculate the average of up to 100 unique [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices filtered by a randMask and plots the result on the chart:
