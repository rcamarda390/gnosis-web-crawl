---
title: "Profiling and optimization: Minimizing historical buffer calculations (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Minimizing historical buffer calculations (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-38.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-40.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Minimizing historical buffer calculations (cont. 5).

## Minimizing historical buffer calculations (cont. 5)

With this change, our script no longer needs to re-execute across all the historical data to determine the buffer size. As we see in the [profiled results](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) below, the number of global code executions now aligns with the number of chart bars, and the script took substantially less time to complete all of its historical executions:

Note that:
- This script only requires up to the most recent 501 historical bars to calculate its drawing output. In this case, another way to optimize resource usage is to include calc_bars_count = 501 in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function, which reduces unnecessary script executions by restricting the historical data the script can calculate across to 501 bars.

Notice

When using [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) to explicitly define the buffer size for a series, ensure that the script does not reference more past bars than specified during its executions. If the specified buffer size is insufficient, the runtime system still re-executes the script across historical bars to calculate an appropriate size, leading to increased resource use.

Additionally, it’s crucial to understand that large buffers elevate a script’s memory use. Choosing buffer sizes that are larger than what a script needs is a suboptimal practice that yields no benefit. In some cases, excessively large buffers can cause a script to exceed its memory limits. Therefore, when defining a buffer’s size, choose the smallest possible size that accommodates the script’s historical references. For example, if a script requires only 500 past values from a series, set the buffer’s size to 500 bars. Setting the buffer to include 5000 bars in such a case causes the script to use significantly more memory than necessary.

## Working around Profiler overhead

Since the [Pine Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) must perform extra calculations to collect performance data, as explained in [this section](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), the time it takes to execute a script increases while profiling.

Most scripts will run as expected with the Profiler's overhead included. However, when a complex script's runtime approaches a [plan's limit](https://www.tradingview.com/support/solutions/43000579793/), using the [Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) on it may cause its runtime to exceed the limit. Such a case indicates that the script likely needs [optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), but it can be challenging to know where to start without being able to [profile the code](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md). The most effective workaround in this scenario is reducing the number of bars the script must execute on. Users can achieve this reduction in any of the following ways:
- Selecting a dataset that has fewer data points in its history, e.g., a higher timeframe or a symbol with limited data
- Using conditional logic to limit code executions to a specific time or bar range
- Including a calc_bars_count argument in the script's declaration statement to specify how many recent historical bars it can use

Reducing the number of data points works in most cases because it directly decreases the number of times the script must execute, typically resulting in less accumulated runtime.
