---
title: "To Pine Script® version 6: Boolean values cannot be ​na​ (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Boolean values cannot be ​na​ (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-7.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Boolean values cannot be ​na​ (cont. 3).

## Boolean values cannot be ​na​ (cont. 3)

Fix: Remove any [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na), [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz), and [fixnan()](https://www.tradingview.com/pine-script-reference/v6/#fun_fixnan) functions that run on “bool” values. Ensure that all “bool” values are correctly interpreted as true or false states only. If your code logic requires a third [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) state to execute as intended, rewrite the code using a different type or structure to achieve the previous three-state behavior.

To adapt our code to Pine v6, we must first remove the following line to resolve the initial compilation error:

```
na(isLong)      => color.new(color.red, 40)
```

In v6, the undefined condition (strategy.position_size == 0) now returns false instead of na. Consequently, the script incorrectly highlights the bars where there are no trade positions the same color as those where there are short positions, since isLong has the same false result for both conditions:

We want to distinguish between three unique states: long positions, short positions, and no entered positions. Therefore, using a two-state Boolean variable in v6 is no longer suitable. Instead, to maintain our desired behavior, we must rewrite the v6 code to replace the “bool” variable with a different type. For example, we can use an “int” variable to represent our three different position_size states using -1, 0, and 1:

## Boolean values cannot be ​na​ (cont. 4)

```
//@version=6
strategy("Bool `na` demo v6", overlay=true, margin_long=100, margin_short=100)

// Strategy's long and short trades are based on moving average cross over/under.
longCondition = ta.crossover(ta.sma(close, 14), ta.sma(close, 28))
if (longCondition)
    strategy.entry("My Long Entry Id", strategy.long)

shortCondition = ta.crossunder(ta.sma(close, 14), ta.sma(close, 28))
if (shortCondition)
    strategy.entry("My Short Entry Id", strategy.short)

//@variable Integer variable that tracks the current direction of the trade.
// Is `-1` when `position_size` is less than 0 (short), `+1` when `position_size` is greater than 0 (long),
//  and `0` when `position_size` is equal to 0 (no trades).
int tradeDirection = if strategy.position_size < 0
    -1
else if strategy.position_size > 0
    1
else    //strategy.position_size == 0
    0

//@variable Background color, set depending on the `tradeDirection`.
color directionColor = switch
    tradeDirection == 1  => color.new(color.blue, 90)        // Blue color if long position.
    tradeDirection == -1 => color.new(color.orange, 90)      // Orange color if short position.
    tradeDirection == 0  =>  na                                // No color if no position.
bgcolor(directionColor)

// On the first bar, display the value of `tradeDirection` in a table for reference.
var table t = table.new(position.bottom_right, 2, 3, color.yellow, frame_color = color.black, frame_width = 1)
if barstate.isfirst
    t.cell(0, 0, "On first bar")
    t.cell(0, 1, "`tradeDirection` value:", bgcolor = color.new(color.green, 60))
    t.cell(1, 1, str.tostring(tradeDirection), bgcolor = color.new(color.green, 60))

    //@variable A "string" representation of `tradeDirection` value on current bar.
    string directionString = tradeDirection == 1 ? "Long" : tradeDirection == -1 ? "Short" : "No entered positions"
    t.cell(0, 2, "State: ")
    t.cell(1, 2, directionString)

if barstate.islastconfirmedhistory
    //@variable A "string" representation of `tradeDirection`  value on current bar.
    string directionString = tradeDirection == 1 ? "Long" : tradeDirection == -1 ? "Short" : "No entered positions"
    label.new(bar_index, high, "On last bar \n `tradeDirection` value: " + str.tostring(tradeDirection)
         + "\n State: " + directionString)
```
