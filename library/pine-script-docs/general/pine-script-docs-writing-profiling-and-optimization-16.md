---
title: "Profiling and optimization: A look into the Profiler's inner workings (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: A look into the Profiler's inner workings (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-17.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: A look into the Profiler's inner workings (cont. 3).

## A look into the Profiler's inner workings (cont. 3)

Note that:
- This example is pseudocode that provides a basic outline of the internal calculations the Profiler applies to collect performance data. Saving this example in the Pine Editor will result in a compilation error since long, System.timeNow(), and registerPerf() do not represent Pine Script code.
- These internal calculations that the Profiler wraps a script with require additional computational resources, which is why a script's runtime increases while profiling. Programmers should always interpret the results as estimates since they reflect a script's performance with the extra calculations included.

After running the wrapped script to collect performance data, additional internal calculations organize the results and display relevant information inside the Pine Editor:

The “Line time” calculation for [code blocks](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) also occurs at this stage, as the Profiler cannot individually wrap [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) headers or the conditional statements in [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) or [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structures. This field's value represents the difference between a block's total time and the sum of its local code times, which is why the “Line time” value for a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) block or an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) block with else if expressions represents the time spent on all the structure's conditional statements, not just the block's initial line of code. If a programmer requires more granular information for each conditional expression in such a block, they can reorganize the logic into a nested [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure, as explained [here](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md).

## A look into the Profiler's inner workings (cont. 4)

NoteThe Profiler cannot collect individual performance data for any required internal calculations and display their results inside the Pine Editor. Consequently, the time values the Profiler displays for all code regions in a script do not add up to 100% of its total runtime.
