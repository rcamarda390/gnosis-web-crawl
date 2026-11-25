---
title: "Tables: Creating a display panel (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/tables
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Tables: Creating a display panel (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-tables-6.md
---

# Tables

> Source: https://www.tradingview.com/pine-script-docs/visuals/tables · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Tables: Creating a display panel (cont. 1).

## Creating a display panel (cont. 1)

```
//@version=6
indicator("Price vs MA", "", true)

var string GP1 = "Moving averages"
int     masQtyInput    = input.int(20, "Quantity", minval = 1, maxval = 40, group = GP1, tooltip = "1-40")
int     masStartInput  = input.int(20, "Periods begin at", minval = 2, maxval = 200, group = GP1, tooltip = "2-200")
int     masStepInput   = input.int(20, "Periods increase by", minval = 1, maxval = 100, group = GP1, tooltip = "1-100")

var string GP2 = "Display"
string  tableYposInput = input.string("top", "Panel position", inline = "11", options = ["top", "middle", "bottom"], group = GP2)
string  tableXposInput = input.string("right", "", inline = "11", options = ["left", "center", "right"], group = GP2)
color   bullColorInput = input.color(color.new(color.green, 30), "Bull", inline = "12", group = GP2)
color   bearColorInput = input.color(color.new(color.red, 30), "Bear", inline = "12", group = GP2)
color   neutColorInput = input.color(color.new(color.gray, 30), "Neutral", inline = "12", group = GP2)

//@variable The table's `position.*` argument based on the chosen `tableXposInput` and `tableYposInput`.
var string tablePosition = switch
    tableXposInput == "left"   and tableYposInput == "top"    => position.top_left
    tableXposInput == "left"   and tableYposInput == "middle" => position.middle_left
    tableXposInput == "left"   and tableYposInput == "bottom" => position.bottom_left
    tableXposInput == "center" and tableYposInput == "top"    => position.top_center
    tableXposInput == "center" and tableYposInput == "middle" => position.middle_center
    tableXposInput == "center" and tableYposInput == "bottom" => position.bottom_center
    tableXposInput == "right"  and tableYposInput == "top"    => position.top_right
    tableXposInput == "right"  and tableYposInput == "middle" => position.middle_right
    tableXposInput == "right"  and tableYposInput == "bottom" => position.bottom_right

var table panel = table.new(tablePosition, 2, masQtyInput + 1)
if barstate.islast
    // Table header.
    table.cell(panel, 0, 0, "MA", bgcolor = neutColorInput)
    table.cell(panel, 1, 0, "Value", bgcolor = neutColorInput)

int period = masStartInput
for i = 1 to masQtyInput
    // ————— Call MAs on each bar.
    float ma = ta.sma(close, period)
    // ————— Only execute table code on last bar.
    if barstate.islast
        // Period in left column.
        table.cell(panel, 0, i, str.tostring(period), bgcolor = neutColorInput)
        // If MA is between the open and close, use neutral color. If close is lower/higher than MA, use bull/bear color.
        bgColor = close > ma ? open < ma ? neutColorInput : bullColorInput : open > ma ? neutColorInput : bearColorInput
        // MA value in right column.
        table.cell(panel, 1, i, str.tostring(ma, format.mintick), text_color = color.black, bgcolor = bgColor)
    period += masStepInput
```

## Creating a display panel (cont. 2)

Note that:
- Users can select the table’s position from the inputs, as well as the bull/bear/neutral colors to be used for the background of the right column’s cells.
- The table’s quantity of rows is determined using the number of MAs the user chooses to display. We add one row for the column headers.
- Even though we populate the table cells on the last bar only, we need to execute the calls to [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dsma) on every bar so they produce the correct results. The compiler warning that appears when you compile the code can be safely ignored.
- We separate our inputs in two sections using group, and join the relevant ones on the same line using inline. We supply tooltips to document the limits of certain fields using tooltip.
