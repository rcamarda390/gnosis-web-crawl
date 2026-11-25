---
title: "Profiling and optimization: Interpreting profiled results (cont. 8)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Interpreting profiled results (cont. 8)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-8.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Interpreting profiled results (cont. 8).

## Interpreting profiled results (cont. 8)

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

// Plot the similarity between the `close` and several offset `close` series.
plot(similarity(close, close[1], 100), "Similarity 1", color.red)
plot(similarity(close, close[2], 100), "Similarity 2", color.orange)
plot(similarity(close, close[4], 100), "Similarity 3", color.green)
plot(similarity(close, close[8], 100), "Similarity 4", color.blue)
plot(similarity(close, close[16], 100), "Similarity 5", color.purple)
```

In this case, the local code results no longer correspond to a single evaluation per script execution. Instead, they represent the combined runtime and executions of the local code from all five calls. As we see below, the results after running this version of the script across the same data show 137,905 executions of the local code, five times the number from when the script only contained one similarity() function call:

## Interpreting profiled results (cont. 9)

NoteIf the local scopes of a script’s [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) contain calls to request.*() functions, the translated form of the script extracts such calls outside the functions’ scopes to evaluate them separately. Consequently, the Profiler’s results for lines with calls to those user-defined functions do not include the time spent on the request.*() calls. See the [section below](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) to learn more.

#### When requesting other contexts

Pine scripts can request data from other contexts, i.e., different symbols, timeframes, or data modifications than what the chart's data uses by calling the request.*() family of functions or specifying an alternate timeframe in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement.

When a script requests data from another context, it evaluates all required scopes and calculations within that context, as explained in the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page. This behavior can affect the runtime of a script's code regions and the number of times they execute.

The Profiler information for any code [line](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) or [block](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) represents the results from executing the code in all necessary contexts, which may or may not include the chart's data. Pine Script determines which contexts to execute code within based on the calculations required by a script's data requests and outputs.
