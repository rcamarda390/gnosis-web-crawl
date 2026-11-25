---
title: "Loops: When loops are necessary (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: When loops are necessary (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-4.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: When loops are necessary (cont. 1).

## When loops are necessary (cont. 1)

The script below uses a [for](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loop to compare the [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) values of lengthInput previous bars with the last historical bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high). Within the loop, it calls [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) to draw a circular [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) above each past bar that has a [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) value exceeding that of the last historical bar:

```
//@version=6
indicator("Necessary loop demo", overlay = true, max_labels_count = 500)

//@variable The number of previous `high` values to compare to the last historical bar's `high`.
int lengthInput = input.int(20, "Length", 1, 500)

if barstate.islastconfirmedhistory
    // Draw a horizontal line segment at the last historical bar's `high` to visualize the level.
    line.new(bar_index - lengthInput, high, bar_index, high, color = color.gray, style = line.style_dashed, width = 2)
    // Create a `for` loop that counts from 1 to `lengthInput`.
    for i = 1 to lengthInput
        // Draw a circular `label` above the bar from `i` bars ago if that bar's `high` is above the current `high`.
        if high[i] > high
            label.new(
                 bar_index - i, na, "", yloc = yloc.abovebar, color = color.purple,
                 style = label.style_circle, size = size.tiny
             )

// Highlight the last historical bar.
barcolor(barstate.islastconfirmedhistory ? color.orange : na, title = "Last historical bar highlight")
```

## When loops are necessary (cont. 2)

Note that:
- Each iteration of the [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop retrieves a previous bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) with the history-referencing operator [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D), using the loop’s counter (i) as the historical offset. The [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) call also uses the counter to determine each label’s x-coordinate.
- The [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement includes the argument max_labels_count = 500, meaning the script can show up to 500 [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) on the chart.
- The script calls [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) to highlight the last historical chart bar, and it draws a horizontal [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) at that bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) for visual reference.

## Common characteristics

The [for](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), [while](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), and [for…in](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loop statements all have similarities in their structure, syntax, and general behavior. Before we explore each specific loop type, let’s familiarize ourselves with these characteristics.
