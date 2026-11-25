---
title: "First indicator: Second version"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/primer/first-indicator
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use First indicator: Second version."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-primer-first-indicator.md
  - by-subject/pine-script-docs/general/pine-script-docs-primer-first-indicator-3.md
---

# First indicator

> Source: https://www.tradingview.com/pine-script-docs/primer/first-indicator · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use First indicator: Second version.

## Second version

The first version of our script calculated the MACD using multiple steps, but because Pine Script is specially designed to write indicators and strategies, [built-in functions](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) exist for many common indicators, including one for MACD: [ta.macd()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dmacd).

Therefore, we can write a second version of our script that takes advantage of Pine’s available built-in functions:

```
//@version=6
indicator("MACD #2")
fastInput = input(12, "Fast length")
slowInput = input(26, "Slow length")
[macdLine, signalLine, histLine] = ta.macd(close, fastInput, slowInput, 9)
plot(macdLine, color = color.blue)
plot(signalLine, color = color.orange)
```

Note that:
- We add [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) so we can change the lengths of the moving averages from the script’s settings.
- We now use the [ta.macd()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dmacd) built-in function to calculate our MACD directly, which replaces three lines of calculations and makes our code easier to read.

Let’s repeat the same process as before to create our new indicator:
1. Open the Pine Editor’s dropdown menu (the arrow at the top-left corner of the Pine Editor pane, beside the script name) and select “Create new/Indicator”.
1. Copy the example script code above. The button on the top-right of the code widget allows you to copy it with a single click.
1. Select all the code already in the editor and replace it with the example code.
1. Save the script by selecting the script name or using the keyboard shortcut Ctrl+S. Choose a name for your script that is different from the previous one (e.g., “MACD #2”).
1. Select “Add to chart” in the Pine Editor’s menu bar. The “MACD #2” indicator appears in a separate pane under the “MACD #1” indicator.

## Second version (cont. 1)

Our second Pine script is now running on the chart. If we double-click on the indicator’s name on the chart, it displays the script’s “Settings/Inputs” tab, where we can now change the fast and slow lengths used in the MACD calculation:

Let’s look at the lines that have changed in the second version of our script:

Line 2: indicator("MACD #2")

 We have changed #1 to #2 so the second version of our indicator displays a different name on the chart.

Line 3: fastInput = input(12, "Fast length")

 Instead of assigning a constant value to the variable, we used the [input()](https://www.tradingview.com/pine-script-reference/v6/#fun_input) function so we can change the length value from the script’s “Settings/Inputs” tab. The default value is 12 and the input field’s label is "Fast length". When we change the value in the “Inputs” tab, the fastInput variable updates to contain the new length and the script re-executes on the chart with that new value. Note that, as our Pine Script [Style guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) recommends, we add Input to the end of the variable’s name to remind us, later in the script, that its value comes from a user input.

Line 4: slowInput = input(26, "Slow length")

 As with fastInput in the previous line, we do the same for the slow length, taking care to use a different variable name, default value, and title string for the input field’s label.

Line 5: [macdLine, signalLine, histLine] = ta.macd(close, fastInput, slowInput, 9)
