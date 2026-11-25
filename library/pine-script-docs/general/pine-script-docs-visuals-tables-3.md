---
title: "Tables: Placing a single value in a fixed position"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/tables
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Tables: Placing a single value in a fixed position."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables-4.md
---

# Tables

> Source: https://www.tradingview.com/pine-script-docs/visuals/tables · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Tables: Placing a single value in a fixed position.

## Placing a single value in a fixed position

Let’s create our first table, which will place the value of ATR in the upper-right corner of the chart. We first create a one-cell table, then populate that cell:

```
//@version=6
indicator("ATR", "", true)
// We use `var` to only initialize the table on the first bar.
var table atrDisplay = table.new(position.top_right, 1, 1)
// We call `ta.atr()` outside the `if` block so it executes on each bar.
myAtr = ta.atr(14)
if barstate.islast
    // We only populate the table on the last bar.
    table.cell(atrDisplay, 0, 0, str.tostring(myAtr))
```

Note that:
- We use the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword when creating the table with [table.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dnew).
- We populate the cell inside an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Dislast) block using [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell).
- When populating the cell, we do not specify the width or height. The width and height of our cell will thus adjust automatically to the text it contains.
- We call ta.atr(14) prior to entry in our [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) block so that it evaluates on each bar. Had we used str.tostring(ta.atr(14)) inside the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) block, the function would not have evaluated correctly because it would be called on the dataset’s last bar without having calculated the necessary values from the previous bars.

Let’s improve the usability and aesthethics of our script:

## Placing a single value in a fixed position (cont. 1)

```
//@version=6
indicator("ATR", "", true)
atrPeriodInput = input.int(14,  "ATR period", minval = 1, tooltip = "Using a period of 1 yields True Range.")

var table atrDisplay = table.new(position.top_right, 1, 1, bgcolor = color.gray, frame_width = 2, frame_color = color.black)
myAtr = ta.atr(atrPeriodInput)
if barstate.islast
    table.cell(atrDisplay, 0, 0, str.tostring(myAtr, format.mintick), text_color = color.white)
```

Note that:
- We used [table.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dnew) to define a background color, a frame color and its width.
- When populating the cell with [table.cell()](https://www.tradingview.com/pine-script-reference/v6/#fun_table%7Bdot%7Dcell), we set the text to display in white.
- We pass [format.mintick](https://www.tradingview.com/pine-script-reference/v6/#const_format%7Bdot%7Dmintick) as a second argument to the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str%7Bdot%7Dtostring) function to restrict the precision of ATR to the chart’s tick precision.
- We now use an input to allow the script user to specify the period of ATR. The input also includes a tooltip, which the user can see when he hovers over the “i” icon in the script’s “Settings/Inputs” tab.
