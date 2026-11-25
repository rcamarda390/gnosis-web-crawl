---
title: "Tables: Creating tables"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/tables
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Tables: Creating tables."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables-3.md
---

# Tables

> Source: https://www.tradingview.com/pine-script-docs/visuals/tables · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Tables: Creating tables.

## Creating tables

When creating a table using [table.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dnew), three parameters are mandatory: the table’s position and its number of columns and rows. Five other parameters are optional: the table’s background color, the color and width of the table’s outer frame, and the color and width of the borders around all cells, excluding the outer frame. All table attributes except its number of columns and rows can be modified using setter functions: [table.set_position()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dset_position), [table.set_bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dset_bgcolor), [table.set_frame_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dset_frame_color), [table.set_frame_width()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dset_frame_width), [table.set_border_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dset_border_color) and [table.set_border_width()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dset_border_width).

Tables can be deleted using [table.delete()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Ddelete), and their content can be selectively removed using [table.clear()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dclear).

## Creating tables (cont. 1)

When populating cells using [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell), you must supply an argument for four mandatory parameters: the table id the cell belongs to, its column and row index using indices that start at zero, and the text string the cell contains, which can be null. Other parameters are optional: the width and height of the cell, the text’s attributes (color, horizontal and vertical alignment, size, formatting), and the cell’s background color. All cell attributes can be modified using setter functions: [table.cell_set_text()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell_set_text), [table.cell_set_width()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell_set_width), [table.cell_set_height()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell_set_height), [table.cell_set_text_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell_set_text_color), [table.cell_set_text_halign()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell_set_text_halign), [table.cell_set_text_valign()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell_set_text_valign), [table.cell_set_text_size()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell_set_text_size), [table.cell_set_text_formatting()](https://www.tradingview.com/pine-script-reference/v6/#fun_table.cell_set_text_formatting), and [table.cell_set_bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell_set_bgcolor).

Keep in mind that each successive call to [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell) redefines all the cell’s properties, deleting any properties set by previous [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell) calls on the same cell.
