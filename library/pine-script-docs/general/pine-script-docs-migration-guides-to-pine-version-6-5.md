---
title: "To Pine Script® version 6: Boolean values cannot be ​na​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Boolean values cannot be ​na​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-6.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Boolean values cannot be ​na​ (cont. 1).

## Boolean values cannot be ​na​ (cont. 1)

Expressions that returned a boolean na value in v5 now return false. For example, using the history-referencing operator [] on the very first bar of the dataset to request a historical value of a “bool” variable returned na in v5, because no past bars exist, but in Pine v6 it returns false.
-

Functions that explicitly check whether a value is na – specifically, [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na), [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz), and [fixnan()](https://www.tradingview.com/pine-script-reference/v6/#fun_fixnan) – do not accept “bool” arguments in v6.

This example v5 script creates a simple [strategy](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) that switches between long and short positions when two moving averages cross. An [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if)-statement assigns true or false to a “bool” variable isLong to track the trade’s long or short direction, using the strategy’s positive (> 0) or negative (< 0) [position size](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). However, when the position size is zero, neither of these conditions are valid. In v5, the undefined condition (== 0) assigns na to the variable isLong.

Therefore, a boolean na value occurs on the first few bars in the dataset before the strategy enters any positions. We can visualize the three “bool” states by setting the [background color](by-subject/pine-script-docs/general/pine-script-docs-visuals-backgrounds.md) based on the value of isLong:

## Boolean values cannot be ​na​ (cont. 2)

```
//@version=5
strategy("Bool `na` demo v5", overlay=true, margin_long=100, margin_short=100)

// Strategy's long and short trades are based on moving average cross over/under.
longCondition = ta.crossover(ta.sma(close, 14), ta.sma(close, 28))
if (longCondition)
    strategy.entry("My Long Entry Id", strategy.long)

shortCondition = ta.crossunder(ta.sma(close, 14), ta.sma(close, 28))
if (shortCondition)
    strategy.entry("My Short Entry Id", strategy.short)

//@variable Boolean variable that tracks the current direction of the trade.
// Is `true` when `position_size` is greater than 0 (long), and `false` when `position_size` is less than 0 (short).
bool isLong = if strategy.position_size > 0
    true
else if strategy.position_size < 0
    false
// When `position_size` is equal to 0, neither condition is met. In v5, an undefined condition sets `isLong` to `na`.

//@variable Background color, set depending on the state of `isLong` (`true`/`false`/`na`).
color stateColor = switch
    isLong == true  => color.new(color.blue, 90)        // Blue color if long position.
    isLong == false => color.new(color.orange, 90)      // Orange color if short position.
    na(isLong)      => color.new(color.red, 40)         // Red color if no position. Note this line is invalid in v6.
bgcolor(stateColor)

// On the first bar, display the raw value of `isLong` in a table.
if barstate.isfirst
    var table t = table.new(position. bottom_right, 2, 4, color.yellow, frame_color = color.black, frame_width = 1)
    t.cell(0, 0, "On first bar")
    t.cell(0, 1, "`isLong` raw value:", bgcolor = color.new(color.red, 40))
    t.cell(1, 1, str.tostring(isLong), bgcolor = color.new(color.red, 40))
    // Compare `isLong` value to Boolean `true` and `false` values.
    t.cell(0, 2, "`isLong` == `true`?")
    t.cell(1, 2, str.tostring(isLong == true))
    t.cell(0, 3, "`isLong` == `false`?")
    t.cell(1, 3, str.tostring(isLong == false))
```
