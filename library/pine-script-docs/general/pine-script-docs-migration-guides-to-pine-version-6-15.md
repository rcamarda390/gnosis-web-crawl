---
title: "To Pine Script® version 6: History of UDT fields (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: History of UDT fields (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-16.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: History of UDT fields (cont. 3).

## History of UDT fields (cont. 3)

```
//@version=6
indicator("UDT history-referencing demo", overlay = true)

//@type A custom type to hold bar's `label` settings based on bar's direction.
//Includes bar direction, label style and color, and "string" percentage difference between bar's `open` and `close`.
type LblSettings
    bool isUp = false
    string lblStyle
    color lblColor
    string diff

//@variable A `LblSettings` instance declared on every bar.
LblSettings infoObject = LblSettings.new()

// Set the `LblSettings` object fields based on current bar's direction and price information.
infoObject.isUp := close > open
infoObject.lblStyle := infoObject.isUp ? label.style_arrowup : label.style_arrowdown
infoObject.lblColor := infoObject.isUp ? color.green : color.red
infoObject.diff := str.tostring((close - open) / open * 100, "#.##") + "%"

// Display a new `label` on each bar using its `infoObject` settings.
label.new(bar_index, high, infoObject.diff, style = infoObject.lblStyle,
     color = infoObject.lblColor, textcolor = infoObject.lblColor)

// Highlight the bar that is 10 bars back from the last bar.
bgcolor(bar_index == last_bar_index - 10 ? color.yellow : na)

// On last bar, output table cell to display `LblSettings` object's `lblStyle` and `diff` fields from 10 bars back.
if barstate.islast
    var table t = table.new(position.bottom_right, 1, 1, color.yellow)

    // In v6, cannot use `[]` on UDT fields (e.g., `infoObject.lblStyle[10]` is invalid).
    // Instead, Use `[]` to reference UDT object's history, wrapped in parentheses, then retrieve its fields.
    //@variable The `lblStyle` field value from 10 bars back. Is either `label.style_arrowdown` or `label.style_arrowup`.
    string historicArrowStyle = (infoObject[10]).lblStyle
    //@variable The `diff` field value (percentage difference between `close` and `open`) from 10 bars back.
    string historicPercentDifference = (infoObject[10]).diff

    //@variable Text displayed in table cell. Set based on the `lblStyle` and `diff` fields from 10 bars back.
    string txt = "10 bars back: Arrow was "
         + (historicArrowStyle == label.style_arrowdown ? "DOWN" : "UP")
         + " by " + historicPercentDifference
    t.cell(0, 0, txt, text_size = size.large)
```

## Timeframes must include a multiplier

The [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) variable holds a “string” that represents the chart’s timeframe, typically consisting of a quantity (multiplier) and unit.

In v5, the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) variable does not include a quantity when the chart timeframe has a multiplier of 1. Instead, the string consists of only the timeframe unit, e.g., "D", "W", "M". This is inconsistent with the timeframe strings for these same units at higher intervals, e.g., "2D", "3M".

To simplify the timeframe format in v6, the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) variable now always includes a multiplier with its timeframe unit. So, "D" becomes "1D", "W" becomes "1W", and "M" becomes "1M".

This change might affect the behavior of older scripts that used == to compare the value of [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) with the “string” representation of a timeframe directly (e.g., timeframe.period == "D").

To show the difference between the v5 and v6 [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) variables, we ran the script below on a daily chart (1D) for each Pine version. The script displays the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) string in a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), and compares the variable’s value with the “string” literals "D" and "1D":
