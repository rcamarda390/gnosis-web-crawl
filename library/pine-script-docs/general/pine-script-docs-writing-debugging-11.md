---
title: "Debugging: Labels (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Labels (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-12.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Labels (cont. 2).

## Labels (cont. 2)

Note that:
- The [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) calls include force_overlay = true, meaning the labels always appear on the main chart pane.
- Unlike the example in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section, this script’s outputs are subject to rollback, meaning the information shown on a bar reflects only the bar’s latest data. The script does not show information for all realtime bar updates.

The above example allows users to inspect the script’s confirmed values or latest updates on any bar that has a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) drawing. However, each bar’s results are legible only when the labels do not overlap.

An alternative, more compact way to display text with labels on successive bars is to utilize the [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) function’s tooltip parameter instead of the text parameter, as labels show their tooltips only when the mouse pointer hovers over them.

In the script version below, we changed all the [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) calls to use debugText as the tooltip argument instead of the text argument. Now, we can view a specific bar’s information without visual clutter from other nearby labels:

## Labels (cont. 3)

```
//@version=6
indicator("Drawing tooltips on successive bars demo", "Average bar ratio")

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

When drawing labels across successive bars, it’s important to note that the maximum number of labels a script can display is 500. As such, the examples above allow users to inspect information for only the most recent 500 chart bars.

## Labels (cont. 4)

For successive labels on earlier bars, programmers can create conditional logic that limits the drawings to specific time ranges, e.g.:

```

if time >= startTime and time <= endTime

    <create_drawing_id>
```

Below, we added a condition to the script that draws a label only when the bar’s [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) is between the [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.left_visible_bar_time) and [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) values. This logic restricts the drawings to visible chart bars, allowing us to scroll through the chart and inspect labels on any bar:
