---
title: "Tables: Displaying a heatmap (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/tables
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Tables: Displaying a heatmap (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables-6.md
---

# Tables

> Source: https://www.tradingview.com/pine-script-docs/visuals/tables · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Tables: Displaying a heatmap (cont. 2).

## Displaying a heatmap (cont. 2)

- We use dynamic color generation to create different transparencies of our base colors as needed.
- Contrary to other objects displayed in Pine scripts, this heatmap’s cells are not linked to chart bars. The configured lookback period determines how many table cells the heatmap contains, and the heatmap will not change as the chart is panned horizontally, or scaled.
- The maximum number of cells that can be displayed in the script’s visual space will depend on your viewing device’s resolution and the portion of the display used by your chart. Higher resolution screens and wider windows will allow more table cells to be displayed.

## Tips

- When creating tables in strategy scripts, keep in mind that unless the strategy uses calc_on_every_tick = true, table code enclosed in [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Dislast) blocks will not execute on each realtime update, so the table will not display as you expect.
- Keep in mind that successive calls to [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell) overwrite the cell’s properties specified by previous [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell) calls. Use the setter functions to modify a cell’s properties.
- Remember to control the execution of your table code wisely by restricting it to the necessary bars only. This saves server resources and your charts will display faster, so everybody wins.

 [

Previous

####   Plots  ](/pine-script-docs/visuals/plots) [

Next

####  Text and shapes   ](/pine-script-docs/visuals/text-and-shapes)

## On this page[

- Introduction](#introduction)[
- Creating tables](#creating-tables)[
- Placing a single value in a fixed position](#placing-a-single-value-in-a-fixed-position)[
- Coloring the chart’s background](#coloring-the-charts-background)[
- Creating a display panel](#creating-a-display-panel)[
- Displaying a heatmap](#displaying-a-heatmap)[
- Tips](#tips)
