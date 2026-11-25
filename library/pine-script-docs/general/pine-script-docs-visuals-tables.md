---
title: "Tables"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/tables
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Tables."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables-2.md
---

# Tables

> Source: https://www.tradingview.com/pine-script-docs/visuals/tables · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Tables.

## Introduction

Tables are objects that can be used to position information in specific and fixed locations in a script’s visual space. Contrary to all other plots or objects drawn in Pine Script®, tables are not anchored to specific bars; they float in a script’s space, whether in overlay or pane mode, in studies or strategies, independently of the chart bars being viewed or the zoom factor used.

Tables contain cells arranged in columns and rows, much like a spreadsheet. They are created and populated in two distincts steps:
1. A table’s structure and key attributes are defined using [table.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dnew), which returns a table ID that acts like a pointer to the table, just like label, line, or array IDs do. The [table.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dnew) call will create the table object but does not display it.
1. Once created, and for it to display, the table must be populated using one [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell) call for each cell. Table cells can contain text, or not. This second step is when the width and height of cells are defined.

Most attributes of a previously created table can be changed using table.set_*() setter functions. Attributes of previously populated cells can be modified using table.cell_set_*() functions.

A table is positioned in an indicator’s space by anchoring it to one of nine references: the four corners or midpoints, including the center. Tables are positioned by expanding the table from its anchor, so a table anchored to the [position.middle_right](https://www.tradingview.com/pine-script-reference/v6/#const_position%7Bdot%7Dmiddle_right) reference will be drawn by expanding up, down and left from that anchor.

## Introduction (cont. 1)

Two modes are available to determine the width/height of table cells:
- A default automatic mode calculates the width/height of cells in a column/row using the widest/highest text in them.
- An explicit mode allows programmers to define the width/height of cells using a percentage of the indicator’s available x/y space.

Displayed table contents always represent the last state of the table, as it was drawn on the script’s last execution, on the dataset’s last bar. Contrary to values displayed in the Data Window or in indicator values, variable contents displayed in tables will thus not change as a script user moves his cursor over specific chart bars. For this reason, it is strongly recommended to always restrict execution of all table.*() calls to either the first or last bars of the dataset. Accordingly:
- Use the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to declare tables.
- Enclose all other calls inside an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Dislast) block.

Multiple tables can be used in one script, as long as they are each anchored to a different position. Each table object is identified by its own ID. Limits on the quantity of cells in all tables are determined by the total number of cells used in one script.
