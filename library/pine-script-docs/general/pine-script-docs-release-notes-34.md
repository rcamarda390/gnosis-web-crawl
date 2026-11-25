---
title: "Release notes: March 2022 (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: March 2022 (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-33.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-35.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: March 2022 (cont. 1).

## March 2022 (cont. 1)

Added a new optional nth parameter for the [array.min()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.min) and [array.max()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.max) functions.

Added index in [for…in](https://www.tradingview.com/pine-script-reference/v5/#op_for...in) operator. It tracks the current iteration's index.

#### Table merging and cell tooltips
- It is now possible to merge several cells in a table. A merged cell doesn't have to be a header: you can merge cells in any direction, as long as the resulting cell doesn't affect any already merged cells and doesn't go outside of the table's bounds. Cells can be merged with the new [table.merge_cells()](https://www.tradingview.com/pine-script-reference/v5/#fun_table.merge_cells) function.
- Tables now support tooltips, floating labels that appear when you hover over a table's cell. To add a tooltip, pass a string to the tooltip argument of the [table.cell()](https://www.tradingview.com/pine-script-reference/v5/#fun_table.cell) function or use the new [table.cell_set_tooltip()](https://www.tradingview.com/pine-script-reference/v5/#fun_table.cell_set_tooltip) function.

## February 2022

Added templates and the ability to create arrays via templates. Instead of using one of the array.new_*() functions, a template function [array.new<type>()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.new%3Ctype%3E) can be used. In the example below, we use this functionality to create an array filled with float values:

```
//@version=5
indicator("array.new<float> example")
length = 5
var a = array.new<float>(length, close)
if array.size(a) == length
    array.remove(a, 0)
    array.push(a, close)
plot(array.sum(a) / length, "SMA")
```

New functions were added:
- [timeframe.in_seconds(timeframe)](https://www.tradingview.com/pine-script-reference/v5/#fun_timeframe.in_seconds) - converts the timeframe passed to the timeframe argument into seconds.
- [input.text_area()](https://www.tradingview.com/pine-script-reference/v5/#fun_input.text_area) - adds multiline text input area to the Script settings.
- [strategy.closedtrades.entry_id()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.entry_id) - returns the id of the closed trade's entry.
- [strategy.closedtrades.exit_id()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.closedtrades.exit_id) - returns the id of the closed trade's exit.
- [strategy.opentrades.entry_id()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.opentrades.entry_id) - returns the id of the open trade's entry.

## January 2022

Added new functions to clone drawings:
- [line.copy()](https://www.tradingview.com/pine-script-reference/v5/#fun_line.copy)
- [label.copy()](https://www.tradingview.com/pine-script-reference/v5/#fun_label.copy)
- [box.copy()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.copy)
