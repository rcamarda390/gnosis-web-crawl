---
title: "Time: ​last_bar_time​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​last_bar_time​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-21.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​last_bar_time​ (cont. 1).

## ​last_bar_time​ (cont. 1)

```
//@version=6
indicator("`last_bar_time` demo", overlay = true)

if barstate.isfirst
    //@variable A single-cell `table`, created only on the *first* bar, showing the *last* available bar's opening time.
    table displayTable = table.new(position.bottom_right, 1, 1, color.aqua)
    //@variable A "string" containing the `last_bar_time` UNIX timestamp and a custom date and time representation.
    string lastBarTimeText = "`last_bar_time`: "              + str.tostring(last_bar_time)
                             + "\nDate and time (exchange): " + str.format_time(last_bar_time, "dd/MM/yy HH:mm:ss")
    // Initialize the `displayTable` cell with the `lastBarTimeText`.
    displayTable.cell(
         0, 0, lastBarTimeText,
         text_color = color.white, text_size = size.large, text_halign = text.align_left
     )

//@variable Is `true` only on the first occurrence of `barstate.islast`, `false` otherwise.
//          This condition occurs on the bar whose `time` the `last_bar_time` variable refers to on historical bars.
bool isInitialLastBar = barstate.islast and not barstate.islast[1]

if isInitialLastBar
    //@variable A "string" containing the last available bar's `time` value and a custom date and time representation.
    //          Matches the `lastBarTimeText` from the first bar because `last_bar_time` equals this bar's `time`.
    string openTimeText = "`time`: "                       + str.tostring(time)
                          + "\nDate and time (exchange): " + str.format_time(time, "dd/MM/yy HH:mm:ss")
    // Draw a label anchored to the bar's `time` to display the `openTimeText`.
    label.new(
         time, high, openTimeText, xloc.bar_time,
         color = color.purple, textcolor = color.white, size = size.large, textalign = text.align_left
     )

// Highlight the background when `isInitialLastBar` is `true` for visual reference.
bgcolor(barstate.islast ? color.rgb(155, 39, 176, 80) : na, title = "Initial last bar highlight")
```

## ​last_bar_time​ (cont. 2)

Note that:
- The script creates the [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) only on the first bar with the [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islast) state because that bar’s [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) value is what [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) equals on all historical bars. On subsequent bars, the [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) value updates to represent the latest realtime bar’s opening time.
- Updates to [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) on realtime bars do not affect the values on historical bars as the script executes. However, the variable’s series repaints when the script restarts because [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) always references the latest available bar’s opening time.
- This script expresses dates using the "dd/MM/yy" format, meaning the two-digit day appears before the two-digit month, and the month appears before the two-digit representation of the year. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) below for more information.
