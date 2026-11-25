---
title: "Debugging: Labels (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Labels (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-13.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Labels (cont. 5).

## Labels (cont. 5)

```
//@version=6
indicator("Drawing in visible ranges demo", "Average bar ratio")

//@variable The current bar's change from the `open` to `close`.
float numerator = close - open
//@variable The current bar's `low` to `high` range.
float denominator = high - low
//@variable The ratio of the bar's open-to-close change to its full range.
float ratio = numerator / denominator
//@variable The average `ratio` over 10 *non-na* values.
float average = ta.sma(ratio, 10)

// Plot the `average`.
plot(average, "average", color.purple, 3)

if time >= chart.left_visible_bar_time and time <= chart.right_visible_bar_time
    if barstate.isconfirmed
        if denominator == 0
            string debugText = "Division by 0 on confirmed bar!\nBar excluded from the average."
            label.new(bar_index, high, color = color.red, tooltip = debugText, force_overlay = true)
        else
            string debugText = str.format(
                "Values (Confirmed):\nnumerator: {0,number,#.########}\ndenominator: {1,number,#.########}"
                + "\nratio: {2,number,#.########}\naverage: {3,number,#.########}",
                numerator, denominator, ratio, average
            )
            label.new(bar_index, high, tooltip = debugText, force_overlay = true)
    else
        if denominator == 0
            string debugText = "Division by 0 on unconfirmed bar!"
            label.new(bar_index, high, color = color.red, tooltip = debugText, force_overlay = true)
        else
            string debugText = str.format(
                "Values (unconfirmed):\nnumerator: {0,number,#.########}\ndenominator: {1,number,#.########}"
                + "\nratio: {2,number,#.########}\naverage: {3,number,#.########}",
                numerator, denominator, ratio, average
            )
            label.new(bar_index, high, color = color.orange, tooltip = debugText, force_overlay = true)
```

## Labels (cont. 6)

Note that:
- The script restarts each time the [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) of the [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.left_visible_bar_time) or [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) variables change after the user scrolls or zooms on the chart.

#### Drawing at the end of the chart

When debugging information does not change frequently across executions, or only the information from a specific execution requires inspection, programmers often display it using [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) anchored to the end of the chart.

The following example displays price and chart information in four separate labels at the end of the chart. The script’s printLabel() function renders a specified string in a label that always anchors to the last available time in the dataset, regardless of when the function call occurs:
