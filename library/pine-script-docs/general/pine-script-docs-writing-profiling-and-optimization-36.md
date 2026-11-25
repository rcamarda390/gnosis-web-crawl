---
title: "Profiling and optimization: Minimizing historical buffer calculations"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Minimizing historical buffer calculations."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-35.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-37.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Minimizing historical buffer calculations.

## Minimizing historical buffer calculations

Pine scripts create historical buffers for all variables and function calls their outputs depend on. Each buffer contains information about the range of historical values the script can access with the history-referencing operator [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D).

A script automatically determines the required buffer size for all its variables and function calls by analyzing the historical references executed during the first 244 bars in a dataset. When a script only references the history of a calculated value after those initial bars, it will restart its executions repetitively across previous bars with successively larger historical buffers until it either determines the appropriate size or raises a runtime error. Those repetitive executions can significantly increase a script's runtime in some cases.

When a script excessively executes across a dataset to calculate historical buffers, one effective way to improve its performance is explicitly defining suitable buffer sizes using the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function. With appropriate buffer sizes declared explicitly, the script does not need to re-execute across past data to determine the sizes.

## Minimizing historical buffer calculations (cont. 1)

For example, the script below uses a [polyline](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) to draw a basic histogram representing the distribution of calculated source values over 500 bars. On the [last available bar](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md), the script uses a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to look back through historical values of the calculated source series and determine the [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) used by the [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline) drawing. It also [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the value of bar_index + 1 to verify the number of bars it executed across:
