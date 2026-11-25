---
title: "Profiling and optimization: Reducing drawing updates"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Reducing drawing updates."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-27.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Reducing drawing updates.

## Reducing drawing updates

When a script produces [drawing objects](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that change across historical bars, users will only ever see their final results on those bars since the script completes its historical executions when it first loads on the chart. The only time one will see such drawings evolve across executions is during realtime bars, as new data flows in.

Since the evolving outputs from dynamic [drawings](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) on historical bars are never visible to a user, one can often improve a script's performance by eliminating the historical updates that don't impact the final results.

For example, this script creates a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) with two columns and 21 rows to visualize the history of an [RSI](https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/) in a paginated, tabular format. The script initializes the cells of the infoTable on the [first bar](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md), and it references the history of the calculated rsi to update the text and bgcolor of the cells in the second column within a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop on each bar:

## Reducing drawing updates (cont. 1)

```
//@version=6
indicator("Reducing drawing updates demo")

//@variable The first offset shown in the paginated table.
int offsetInput = input.int(0, "Page", 0, 249) * 20

//@variable A table that shows the history of RSI values.
var table infoTable = table.new(position.top_right, 2, 21, border_color = chart.fg_color, border_width = 1)
// Initialize the table's cells on the first bar.
if barstate.isfirst
    table.cell(infoTable, 0, 0, "Offset", text_color = chart.fg_color)
    table.cell(infoTable, 1, 0, "RSI", text_color = chart.fg_color)
    for i = 0 to 19
        table.cell(infoTable, 0, i + 1, str.tostring(offsetInput + i))
        table.cell(infoTable, 1, i + 1)

float rsi = ta.rsi(close, 14)

// Update the history shown in the `infoTable` on each bar.
for i = 0 to 19
    float historicalRSI = rsi[offsetInput + i]
    table.cell_set_text(infoTable, 1, i + 1, str.tostring(historicalRSI))
    table.cell_set_bgcolor(
         infoTable, 1, i + 1, color.from_gradient(historicalRSI, 30, 70, color.red, color.green)
     )

plot(rsi, "RSI")
```

After [profiling](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) the script, we see that the code with the highest impact on performance is the [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that starts on line 20, i.e., the [code block](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) that updates the table's cells:

## Reducing drawing updates (cont. 2)

This critical code region executes excessively across the chart's history, as users will only see the [table’s](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) final historical result. The only time that users will see the [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) update is on the last historical bar and across all subsequent realtime bars. Therefore, we can optimize this script's resource usage by restricting the executions of this code to only the [last available bar](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md).

In this script version, we placed the [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) that updates the [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) cells within an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure that uses [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islast) as its condition, effectively restricting the code block's executions to only the last historical bar and all realtime bars. Now, the script loads more efficiently since all the table's calculations only require one historical execution:
