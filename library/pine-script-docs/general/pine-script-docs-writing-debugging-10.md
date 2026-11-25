---
title: "Debugging: Labels"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Labels."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-11.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Labels.

## Labels

[Labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) display colored shapes and text at specified chart coordinates. In contrast to the outputs of the [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) and [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) functions, labels can display text from “series string” values that change across script executions. Programmers often use labels to visualize the logic of [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) and show text representing information from a script’s global or local scopes.

The most common techniques for debugging with labels include:
- Drawing a label containing key information anchored to every bar that requires inspection.
- Drawing a single label containing information from specific executions at the end of the dataset or visible chart.

#### Drawing on successive bars

When inspecting values of varying magnitudes or different types across bars, a simple approach is to create [formatted strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) containing the necessary debug information and display them in [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) on each bar requiring analysis.

In this example, we’ve modified the “Average bar ratio” script from the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section above. Instead of creating formatted text and displaying information using log.*() function calls, this script formats the values separately, then calls [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) to show the results on the chart within labels anchored to each bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high):

## Labels (cont. 1)

```
//@version=6
indicator("Drawing on successive bars demo", "Average bar ratio")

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
        label.new(bar_index, high, debugText, color = color.red, textcolor = #000000, force_overlay = true)
    else
        string debugText = str.format(
            "Values (Confirmed):\nnumerator: {0,number,#.########}\ndenominator: {1,number,#.########}"
            + "\nratio: {2,number,#.########}\naverage: {3,number,#.########}",
            numerator, denominator, ratio, average
        )
        label.new(bar_index, high, debugText, textcolor = #ffffff, force_overlay = true)
else
    if denominator == 0
        string debugText = "Division by 0 on unconfirmed bar!"
        label.new(bar_index, high, debugText, color = color.red, textcolor = #000000, force_overlay = true)
    else
        string debugText = str.format(
            "Values (unconfirmed):\nnumerator: {0,number,#.########}\ndenominator: {1,number,#.########}"
            + "\nratio: {2,number,#.########}\naverage: {3,number,#.########}",
            numerator, denominator, ratio, average
        )
        label.new(bar_index, high, debugText, color = color.orange, textcolor = #000000, force_overlay = true)
```
