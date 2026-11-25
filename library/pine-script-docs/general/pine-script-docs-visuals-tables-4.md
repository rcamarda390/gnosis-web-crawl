---
title: "Tables: Coloring the chart’s background"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/tables
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Tables: Coloring the chart’s background."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables-5.md
---

# Tables

> Source: https://www.tradingview.com/pine-script-docs/visuals/tables · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Tables: Coloring the chart’s background.

## Coloring the chart’s background

This example uses a one-cell table to color the chart’s background on the bull/bear state of RSI:

```
//@version=6
indicator("Chart background", "", true)
bullColorInput = input.color(color.new(color.green, 95), "Bull", inline = "1")
bearColorInput = input.color(color.new(color.red, 95), "Bear", inline = "1")
// ————— Function colors chart bg on RSI bull/bear state.
colorChartBg(bullColor, bearColor) =>
    var table bgTable = table.new(position.middle_center, 1, 1)
    float r = ta.rsi(close, 20)
    color bgColor = r > 50 ? bullColor : r < 50 ? bearColor : na
    if barstate.islast
        table.cell(bgTable, 0, 0, width = 100, height = 100, bgcolor = bgColor)

colorChartBg(bullColorInput, bearColorInput)
```

Note that:
- We provide users with inputs allowing them to specify the bull/bear colors to use for the background, and send those input colors as arguments to our colorChartBg() function.
- We create a new table only once, using the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to declare the table.
- We use [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell) on the last bar only, to specify the cell’s properties. We make the cell the width and height of the indicator’s space, so it covers the whole chart.

## Creating a display panel

Tables are ideal to create sophisticated display panels. Not only do they make it possible for display panels to always be visible in a constant position, they provide more flexible formatting because each cell’s properties are controlled separately: background, text color, size and alignment, etc.

Here, we create a basic display panel showing a user-selected quantity of MAs values. We display their period in the first column, then their value with a green/red/gray background that varies with price’s position with regards to each MA. When price is above/below the MA, the cell’s background is colored with the bull/bear color. When the MA falls between the current bar’s [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), the cell’s background is of the neutral color:
