---
title: "pine-script-docs errors--RE10139: Other possible error sources and their fixes (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10139
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10139: Other possible error sources and their fixes (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-9.md
---

# pine-script-docs errors--RE10139

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10139 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10139: Other possible error sources and their fixes (cont. 4).

## Other possible error sources and their fixes (cont. 4)

To create a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) object on only one bar, assign the result of the [table.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.new) call to a variable declared with the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword. Then, populate the table on the last bar by placing calls to [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.cell) or the table.cell_set_*() functions inside a [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) that uses [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islast) as its condition. See the [Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) page to learn more.

#### Do not update drawings on historical bars

As with tables, all other [drawing objects](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), such as [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) and [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md), show only their latest states after the script loads on the chart. Users cannot see the visuals update as the script executes across history; users see only the drawing updates that occur on realtime bars.

To help reduce a script’s runtime and memory use, eliminate updates to drawings on historical bars wherever possible. Refer to the [Reducing drawing updates](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section of the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page for more information.

#### Minimize the total drawings stored for a chart

Drawing objects, such as lines and labels, can consume a lot of memory, especially if a script recreates drawings unnecessarily.

## Other possible error sources and their fixes (cont. 5)

For example, if a script draws a line between two points, and then needs to update the line’s coordinates later, newcomers to Pine might opt to delete the existing line and create a new one with the updated coordinates. However, such an approach is inefficient and leads to unnecessary resource consumption. The more efficient approach is to use the built-in setter functions for the drawing type, such as [line.set_x2()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.set_x2), to modify the coordinates of the original drawing without creating a new object.

In general, to help minimize the resource usage of drawings, optimize them by using any of the following approaches:
- Eliminate unnecessary redrawing by assigning a drawing object’s ID to a variable declared with the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword and modifying that object with the available setter functions.
- Remove unnecessary drawings with the *.delete() functions (e.g., [line.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.delete) and [label.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.delete)) to release resources.
- Reduce a script’s drawing limits by specifying arguments for the max_lines_count, max_labels_count, max_boxes_count, or max_polylines_count parameters of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement.

#### Filter dates in strategies

The total number of trades or orders simulated by [strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) can impact memory consumption. When running strategy scripts that generate frequent orders on large datasets, reduce the number of unnecessary historical orders and trades that persist in memory by limiting the starting point of the strategy.
