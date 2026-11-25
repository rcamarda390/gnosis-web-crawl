---
title: "Data structures: What’s the difference between an array declared with or without ​var​?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: What’s the difference between an array declared with or without ​var​?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-8.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: What’s the difference between an array declared with or without ​var​?.

## What’s the difference between an array declared with or without ​var​?

Using the [var](https://www.tradingview.com/pine-script-reference/v6/#op_var) keyword, a script can declare an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) variable in a script that is initialized only once, during the first iteration on the first chart bar.

Persistent arrays

When an array is declared with [var](https://www.tradingview.com/pine-script-reference/v6/#op_var), it is initialized only once, at the first execution of the script. This allows the array to retain its contents and potentially grow in size across bars, making it ideal for cumulative data collection or tracking values over time.

Non-persistent arrays

Arrays declared without [var](https://www.tradingview.com/pine-script-reference/v6/#op_var) are reinitialized on every new bar, effectively resetting their content. This behavior suits scenarios where calculations are specific to the current bar, and historical data retention is unnecessary.

Example script

Here, we initialize two arrays. Array a is declared without using the [var](https://www.tradingview.com/pine-script-reference/v6/#op_var) keyword, while array b is declared with [var](https://www.tradingview.com/pine-script-reference/v6/#op_var), allowing us to observe and compare their behavior. Throughout the runtime, we incrementally add an element to each array on each bar. We use a [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) to present and compare both the sizes of these arrays and the number of chart bars, effectively illustrating the impact of different declaration methods on array behavior:

## What’s the difference between an array declared with or without ​var​? (cont. 1)

```
//@version=6
indicator("Using `var` with arrays")
//@variable An array that initializes on every bar.
a = array.new<float>()
array.push(a, close)
//@variable An array that expands its size by 1 on each bar.
var b = array.new<float>(0)
array.push(b, close)
// Populate a table on the chart's last bar to display the sizes of the arrays and compare it to the number of chart bars.
if barstate.islast
    var table displayTable = table.new(position.middle_right, 2, 3)
    table.cell(displayTable, 0, 0, "Array A size:",             text_color = chart.fg_color, text_halign = text.align_right)
    table.cell(displayTable, 1, 0, str.tostring(a.size()),      text_color = chart.fg_color, text_halign = text.align_left)
    table.cell(displayTable, 0, 1, "Array B size:",             text_color = chart.fg_color, text_halign = text.align_right)
    table.cell(displayTable, 1, 1, str.tostring(b.size()),      text_color = chart.fg_color, text_halign = text.align_left)
    table.cell(displayTable, 0, 2, "Number of chart bars:",     text_color = chart.fg_color, text_halign = text.align_right)
    table.cell(displayTable, 1, 2, str.tostring(bar_index + 1), text_color = chart.fg_color, text_halign = text.align_left)
```

Results
- Array A (Non-Persistent): This array is reset at the beginning of each new bar. As a result, despite adding elements on each bar, its size remains constant, reflecting only the most recent addition.
- Array B (Persistent): This array retains its elements and accumulates new entries across bars, mirroring the growing count of chart bars. This persistent nature of the array shows its ability to track or aggregate data over the script’s runtime.

For further details, consult the sections concerning variable [declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) and their use in [array declarations](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) in the User Manual.
