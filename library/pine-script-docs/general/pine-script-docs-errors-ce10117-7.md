---
title: "pine-script-docs errors--CE10117: Reducing identical expressions and functions (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Reducing identical expressions and functions (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-8.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Reducing identical expressions and functions (cont. 3).

## Reducing identical expressions and functions (cont. 3)

NoteThis optimization applies only to non-exported functions that can be verified as identical at compile time. It does not affect equivalent definitions that use rearranged calculations, reference types, or code that produces varying results. Exported functions and methods always add tokens to a compiled [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md), even if two or more of the functions are structurally identical. Programmers can often check whether a duplicate function is removed during compilation by [profiling](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) the script. See the [Insignificant, unused, and redundant code](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section of the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page to learn more. If two or more functions are structurally different but produce equivalent results, programmers can remove the redundant functions manually to reduce the compiled size.

To illustrate this behavior, the following script includes the posPercent() function from our previous example, along with a separate function named f() that follows the same structure and differs only in its identifiers. The script executes one posPercent() call and one f() call, then plots the results:

## Reducing identical expressions and functions (cont. 4)

```
//@version=6
indicator("Removing identical functions demo")

//@function Calculates the percentage of positive values in the `source` series over a specified length.
posPercent(float source, int length) =>
    float posSum = math.sum(source > 0 ? 1 : 0, length)
    log.info(str.tostring(posSum))
    float result = 100 * posSum / length

//@function A copy of `posPercent()`. Follows an identical structure, but uses different identifiers.
f(float s, int l) =>
    float ps = math.sum(s > 0 ? 1 : 0, l)
    log.info(str.tostring(ps))
    float r  = 100 * ps / l

//@variable The ratio of the bar's body range to its wick range.
float barRatio = (close - open) / (high - low)

// Plot the results from calls to both functions.
plot(posPercent(barRatio, 10))
plot(f(barRatio, 20)) // The compiled script treats this `f()` call as a call to `posPercent()`.
```

Aside from differences in identifiers, both functions in the script are identical. They have the same required parameters, rely on the same value types, perform calculations in the same order, and return matching values when passed the same arguments. The compiler recognizes this pattern and includes tokens for only the first function definition in the IL translation. After this transformation, the f() call is treated as a call to posPercent(). Therefore, the above script has the same compiled form as the script below:

```
//@version=6
indicator("Removing identical functions demo")

//@function Calculates the percentage of positive values in the `source` series over a specified length.
posPercent(float source, int length) =>
    float posSum = math.sum(source > 0 ? 1 : 0, length)
    log.info(str.tostring(posSum))
    float result = 100 * posSum / length

//@variable The ratio of the bar's body range to its wick range.
float barRatio = (close - open) / (high - low)

// Plot the results from two calls to the function.
plot(posPercent(barRatio, 10))
plot(posPercent(barRatio, 20))
```

## Reducing identical expressions and functions (cont. 5)

Note that:
- If we profile the previous script that contains an f() call, the [Pine Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) does not display any performance data next to the lines in that function’s definition. Instead, it shows combined performance results for both function calls next to the posPercent() definition, confirming that the duplicate function is removed during translation.
