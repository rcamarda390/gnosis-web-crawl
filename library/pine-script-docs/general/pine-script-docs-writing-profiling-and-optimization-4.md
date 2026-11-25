---
title: "Profiling and optimization: Interpreting profiled results (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Interpreting profiled results (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-5.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Interpreting profiled results (cont. 2).

## Interpreting profiled results (cont. 2)

For a line at the start of a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) or [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), the Profiler bar and percentage represent the relative portion of the script's runtime spent on the entire code block, not just the single line. The corresponding tooltip displays four fields:
- The “Code block range” field indicates the range of lines included in the structure.
- The “Time” field shows the code block's runtime percentage, the time spent on all block executions, and the script's total runtime.
- The “Line time” field shows the runtime percentage for the block's initial line, the time spent on that line, and the script's total runtime. The interpretation differs for [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) blocks or [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) blocks with else if statements, as the values represent the total time spent on all the structure's conditional statements. See below for more information.
- The “Executions” field shows the number of times the code block executed while running the script.

Here, we hovered over the space next to line 19 in our initial script, the beginning of a simple [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure without else if statements. As we see below, the tooltip shows performance information for the entire code block and the current line:

```
if math.abs(close - 0.5 * (upperPercentile + lowerPercentile)) > 0.5 * (upperPercentile - lowerPercentile)
    array.push(upperDistances, math.max(close - upperPercentile, 0.0))
    array.shift(upperDistances)
    array.push(lowerDistances, math.max(lowerPercentile - close, 0.0))
    array.shift(lowerDistances)
```

## Interpreting profiled results (cont. 3)

Note that:
- The “Time” field shows that the total time spent evaluating the structure 20,685 times was 7.2 milliseconds.
- The “Line time” field indicates that the runtime spent on the first line of this [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure was about three milliseconds.

Users can also inspect the results from lines and nested blocks within a code block's range to gain more granular performance insights. Here, we hovered over the space next to line 20 within the code block to view its [single-line result](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md):

Note that:
- The number of executions shown is less than the result for the entire code block, as the condition that controls the execution of this line does not return true all the time. The opposite applies to the code inside [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) since each execution of a loop statement can trigger several executions of the loop's local block.

When profiling a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure or an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure that includes else if statements, the “Line time” field will show the time spent executing all the structure's conditional expressions, not just the block's first line. The results for the lines inside the code block range will show runtime and executions for each local block. This format is necessary for these structures due to the Profiler's calculation and display constraints. See [this section](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) for more information.
