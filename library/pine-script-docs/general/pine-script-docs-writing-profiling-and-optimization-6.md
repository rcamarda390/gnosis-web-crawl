---
title: "Profiling and optimization: Interpreting profiled results (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Interpreting profiled results (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-7.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Interpreting profiled results (cont. 6).

## Interpreting profiled results (cont. 6)

Note that:
- This same process can also apply to [ternary operations](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). When a complex ternary expression's operands contain significant calculations, reorganizing the logic into a nested [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure allows more detailed Profiler results, making it easier to spot critical parts.

#### User-defined function calls

[User-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) are functions written by users. They encapsulate code sequences that a script may execute several times. Users often write functions and methods for improved code modularity, reusability, and maintainability.

The indented lines of code within a function represent its local scope, i.e., the sequence that executes each time the script calls it. Unlike code in a script's global scope, which a script evaluates once on each execution, the code inside a function may activate zero, one, or multiple times on each script execution, depending on the conditions that trigger the calls, the number of calls that occur, and the function's logic.

This distinction is crucial to consider while interpreting Profiler results. When a profiled code contains [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) calls:
- The results for each function call reflect the runtime allocated toward it and the total number of times the script activated that specific call.
- The time and execution information for all local code inside a function's scope reflects the combined results from all calls to the function.

## Interpreting profiled results (cont. 7)

This example contains a user-defined similarity() function that estimates the similarity of two series, which the script calls only once from the global scope on each execution. In this case, the Profiler's results for the code inside the function's body correspond to that specific call:

```
//@version=6
indicator("User-defined function calls demo")

//@function Estimates the similarity between two standardized series over `length` bars.
//          Each individual call to this function activates its local scope.
similarity(float sourceA, float sourceB, int length) =>
    // Standardize `sourceA` and `sourceB` for comparison.
    float normA = (sourceA - ta.sma(sourceA, length)) / ta.stdev(sourceA, length)
    float normB = (sourceB - ta.sma(sourceB, length)) / ta.stdev(sourceB, length)
    // Calculate and return the estimated similarity of `normA` and `normB`.
    float abSum = math.sum(normA * normB, length)
    float a2Sum = math.sum(normA * normA, length)
    float b2Sum = math.sum(normB * normB, length)
    abSum / math.sqrt(a2Sum * b2Sum)

// Plot the similarity between the `close` and an offset `close` series.
plot(similarity(close, close[1], 100), "Similarity 1", color.red)
```

Let's increase the number of times the script calls the function each time it executes. Here, we changed the script to call our [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) five times:
