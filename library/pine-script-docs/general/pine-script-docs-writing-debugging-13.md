---
title: "Debugging: Labels (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Labels (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-14.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Labels (cont. 7).

## Labels (cont. 7)

```
//@version=6
indicator("Drawing labels at the end of the chart demo", "Chart info", true, behind_chart = false)

//@function         Draws a label to display the `info` text at the latest available time.
//                  Each instance of a call to this function updates its label text across executions.
//@param info       The string to display.
//@param price      Optional. The y-coordinate of the label. If `na`, the function draws the label above the last bar.
//                  The default is `na`.
//@param textColor  Optional. The color of the displayed text. If `na`, the label uses `chart.fg_color`.
//                  The default is `na`.
//@param size       Optional. The size of the label in typographic points. The default is 18.
//@returns          A `label` object with dynamic text.
printLabel(string info, simple float price = na, simple color textColor = na, simple int size = 18) =>
    var int anchorTime = math.max(last_bar_time, chart.right_visible_bar_time)
    var color col = nz(textColor, chart.fg_color)
    var yloc = na(price) ? yloc.abovebar : yloc.price
    var label result = label.new(
        anchorTime, price, na, xloc.bar_time, yloc, na, label.style_none, col, size, force_overlay = true
    )
    result.set_text(info)

// Call `printLabel()` on the first bar to display "Chart info:" and formatted chart information.
if barstate.isfirst
    printLabel("Chart info:" + str.repeat("\n", 6), textColor = color.teal)
    printLabel(
        str.format(
            "Symbol: {0}, Type: {1}, Timeframe: {2}\nStandard chart: {3}, Replay active: {4}",
            ticker.standard(), syminfo.type, timeframe.period, chart.is_standard,
            str.contains(syminfo.tickerid, "replay")
        ) + str.repeat("\n", 3)
    )

// On the last available bar, call `printLabel()` to display the latest OHLCV values and total bar count.
if barstate.islast
    printLabel(
        str.format(
            "O: {0,number,#.#####}, H: {1,number,#.#####}, L: {2,number,#.#####}, C: {3,number,#.#####}, V: {4}",
            open, high, low, close, str.tostring(volume, format.volume)
        ) + "\n"
    )
    printLabel("Total bars: " + str.tostring(bar_index + 1))
```

## Labels (cont. 8)

Note that:
- The printLabel() function draws one label per function call instance. The label’s x property is the maximum of the [last_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_time) and [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) values, ensuring it appears above the last available bar.
- On each execution of a printLabel() instance, the label’s text property updates to reflect the latest info value.
- The [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) call in the printLabel() function includes force_overlay = true, meaning the drawing always appears in the main chart pane.
- This script uses four distinct printLabel() calls. The first three append repeated newline characters (\n) in the info argument to prevent the label text from overlapping.
