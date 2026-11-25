---
title: "pine-script-docs errors--RE10139: Other possible error sources and their fixes (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10139
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10139: Other possible error sources and their fixes (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-8.md
---

# pine-script-docs errors--RE10139

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10139 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10139: Other possible error sources and their fixes (cont. 2).

## Other possible error sources and their fixes (cont. 2)

If you encounter a buffer error and must manually set the sizes of a script’s historical buffers by using the max_bars_back parameter or the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function, choose the smallest buffer sizes that accommodate your script’s historical references. Setting buffer sizes to store more data than necessary causes an excessive use of memory resources.

#### Minimize historical buffer calculations

As explained above, the Pine Script runtime system creates historical buffers for all variables and expressions in a script. It determines the size of each buffer based on the historical references that the script performs via the [ [] history-referencing operator](/pine-script-docs/language/operators/#-history-referencing-operator) or the functions that reference history internally.

As a script loads on a dataset, historical references to distant points in the dataset can cause the system to reload the script and increase the size of necessary historical buffers. Each increase to historical buffer sizes leads to increased memory consumption. In some cases, excessive buffer resizing can cause the script to exceed the memory limits. Therefore, ensure a script references only necessary historical data in its calculations. When possible, modify the script’s logic to avoid referencing very distant points in history.

## Other possible error sources and their fixes (cont. 3)

Specifying a calc_bars_count argument in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement can help reduce memory issues, because it restricts the number of historical bars that the script can use for its calculations. Similarly, using the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function to manually define the appropriate size for a buffer can help reduce buffer calculations. When using this function to specify the size of historical buffers, choose the smallest possible size that accommodates the script’s historical references, to avoid unnecessary memory use.

To learn more about historical buffer calculations and how to optimize them, see the [Minimizing historical buffer calculations](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section of the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page.

#### Reduce drawing updates for tables

[Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) display only their latest state as of the last available bar on the chart. The previous states of a table on historical bars are not visible to script users. Therefore, updating and displaying tables across historical bars is typically unnecessary. To use the least memory in table drawings, prevent unneccessary updates by defining logic that creates the [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) object once and then populates it on only the last bar.
