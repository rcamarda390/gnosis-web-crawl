---
title: "Profiling and optimization: Profiling a script (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Profiling a script (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-4.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Profiling a script (cont. 3).

## Profiling a script (cont. 3)

Similar to profiling tools for other languages, the Pine Profiler wraps a script and its significant code with [extra calculations](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) to collect performance data. Therefore, a script’s resource usage increases while profiling, and the results are thus estimates rather than precise performance measurements.

Furthermore, the Profiler cannot collect and display individual performance data for the internal calculations that also affect runtime, including the calculations required to track performance, meaning the time values shown for all a script’s code regions do not add up to exactly 100% of its overall runtime.

## Interpreting profiled results

#### Single-line results

For a code line containing single-line expressions, the Profiler bar and displayed percentage represent the relative portion of the script's total runtime spent on that line. The corresponding tooltip displays three fields:
- The “Line number” field indicates the analyzed code line.
- The “Time” field shows the runtime percentage for the line of code, the runtime spent on that line, and the script's total runtime.
- The “Executions” field shows the number of times that specific line executed while running the script.

Here, we hovered the pointer over the space next to line 12 of our profiled code to view its tooltip:

```
float upperPercentile = ta.percentile_linear_interpolation(close, lengthInput, upperPercentInput)
```

Note that:
- The time information for the line represents the time spent completing all executions, not the time spent on a single execution.
- To estimate the average time spent per execution, divide the line's time by the number of executions. In this case, the tooltip shows that line 12 took about 14.1 milliseconds to execute 20,685 times, meaning the average time per execution was approximately 14.1 ms / 20685 = 0.0006816534 milliseconds (0.6816534 microseconds).

When a line of code consists of more than one expression separated by commas, the number of executions shown in the tooltip represents the sum of each expression's total executions, and the time value displayed represents the total time spent evaluating all the line's expressions.

## Interpreting profiled results (cont. 1)

For instance, this global line from our initial example includes two [variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) separated by commas. Each uses the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword, meaning the script only executes them once on the first available bar. As we see in the Profiler tooltip for the line, it counted two executions (one for each expression), and the time value shown is the combined result from both expressions on the line:

```
var upperDistances = array.new<float>(lengthInput), var lowerDistances = array.new<float>(lengthInput)
```

Note that:
- When analyzing scripts with more than one expression on the same line, we recommend moving each expression to a separate line for more detailed insights while profiling, namely if they may contain higher-impact calculations.

When using [line wrapping](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) for readability or stylistic purposes, the Profiler considers all portions of a wrapped line as part of the first line where it starts in the Pine Editor.

For example, although this code from our initial script occupies more than one line in the Pine Editor, it's still treated as a single line of code, and the Profiler tooltip displays single-line results, with the “Line number” field showing the first line in the Editor that the wrapped line occupies:

```
color oscColor = oscillator > 0 ?
     color.from_gradient(oscillator, 0.0, 1.0, color.gray, color.green) :
     color.from_gradient(oscillator, -1.0, 0.0, color.red, color.gray)
```

#### Code block results
