---
title: "Debugging: Tables"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Tables."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-15.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Tables.

## Tables

[Tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) display text within cells arranged in columns and rows at fixed locations in the chart pane’s visual space. In contrast to other [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), which create visuals on the chart at specified coordinates, tables appear at one of nine unique, bar-agnostic locations defined by the position.* constants.

Because tables appear at consistent relative locations in the pane, unaffected by scroll or zoom actions, programmers occasionally use them for on-chart debugging. The most common technique is to draw a single-cell table containing information from specific script executions.

This example contains a printTable() function that calls [table.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.new) and [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.cell) to create a single-cell table that displays dynamic text in a relative location on the main chart pane. The script uses a single call to this function to display the same chart information shown by the example script from the [previous section](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md):

## Tables (cont. 1)

```
//@version=6
indicator("Debugging with single-cell tables demo", "Chart info", true, behind_chart = false)

//@function         Draws a single-cell table to display the `info` text in the top-right corner of the chart.
//@param info       The string to display.
//@param textColor  Optional. The color of the displayed text. If `na`, the table uses `chart.fg_color`.
//                  The default is `na`.
//@param size       Optional. The size of the table's text in typographic points. The default is 18.
//@returns          A single-cell table with dynamic text.
printTable(string info, simple color textColor = na, simple int size = 18) =>
    var color col    = nz(textColor, chart.fg_color)
    var table result = table.new(position.top_right, 1, 1, na, force_overlay = true)
    table.cell(result, 0, 0, info, text_color = col, text_size = size)

// Call `printTable()` on the latest available bar to display chart information in the top-right corner.
if barstate.islast
    printTable(
        str.format(
            "Chart info:\n\nSymbol: {0}, Type: {1}, Timeframe: {2}\nStandard chart: {3}, Replay active: {4}"
            + "\n\nO: {5,number,#.#####}, H: {6,number,#.#####}, L: {7,number,#.#####}, C: {8,number,#.#####}, V: {9}"
            + "\nTotalBars: {10}",
            ticker.standard(), syminfo.type, timeframe.period, chart.is_standard,
            str.contains(syminfo.tickerid, "replay"), open, high, low, close, str.tostring(volume, format.volume),
            bar_index + 1
        )
    )
```

## Tables (cont. 2)

Note that:
- Every new table drawing replaces any existing one that has the same specified position. Therefore, scripts cannot call the printTable() function multiple times to place multiple drawings in a single location, unlike the printLabel() function from the previous section.
- This script calls printTable() only on the last historical bar and all realtime bars because updating tables on each historical bar is an unnecessary use of runtime resources. See the [Reducing drawing updates](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section of the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page for more information.
