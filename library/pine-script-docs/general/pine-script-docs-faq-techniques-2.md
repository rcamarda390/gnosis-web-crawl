---
title: "Techniques: How can I update the right side of all lines or boxes? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I update the right side of all lines or boxes? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-3.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I update the right side of all lines or boxes? (cont. 1).

## How can I update the right side of all lines or boxes? (cont. 1)

This example implements gets the same result using the [line.all](https://www.tradingview.com/pine-script-reference/v6/#var_line.all) built-in array instead:

```
//@version=6
indicator("Update x2 demo", "", true)

int activeLevelsInput = input.int(10, "Number of levels")
int pivotLegsInput    = input.int(5,  "Pivot length")

// Save pivot prices.
float pHi = ta.pivothigh(pivotLegsInput, pivotLegsInput)

// Check for a pivot. Delete the oldest line if the array is over the "Number of levels" limit.
if not na(pHi)
    line newPivotLine = line.new(bar_index[pivotLegsInput], pHi, bar_index, pHi)
    if line.all.size() > activeLevelsInput
        line.all.first().delete()

// Update all line x2 values.
if barstate.islast
    for eachLine in line.all
        eachLine.set_x2(bar_index)
```

## How to avoid repainting when not using the ​request.security()​ function?

Scripts can give deceptive output if they [repaint](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) by behaving differently on historical and elapsed realtime bars. This type of repainting is most commonly caused by requesting data from another context using the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function.

Scripts can also change their output during a realtime bar, as the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) values change. This form of repainting is not normally deceptive or detrimental.

To avoid this kind of repainting and ensure that outputs do not change during a bar, consider the following options:
- Use confirmed values, or the values from the previous bar.
- Set alerts to fire on bar close. Read more about repainting alerts in the FAQ entry [Why is my alert firing at the wrong time?](by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md)
- Use the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) in calculations instead of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close).

For further exploration of these methods, see the PineCoders publication [“How to avoid repainting when NOT using security()”](https://www.tradingview.com/script/s8kWs84i-How-to-avoid-repainting-when-NOT-using-security/).

## How can I trigger a condition n bars after it last occurred?

Using the [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) function, scripts can implement a condition when a certain number of bars have elapsed since the last occurrence of that condition.

The following example script uses the cond condition to plot a blue star when the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value is greater than the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) value for two consecutive bars. Then, the trigger variable is true only if the cond condition is already true and the number of bars elapsed since cond was last true is greater than lengthInput. The script plots a red “O” on the chart, overlaying the blue star, each time these conditions are met. The Data Window displays the count since cond was last true.

```
//@version=6
indicator("`barssince` demo", overlay = true)
int  lengthInput = input.int(3, "Length")
bool cond = close > open and close[1] > open[1]
int  count = ta.barssince(cond[1]) + 1
bool trigger = cond and count > lengthInput
plot(cond ? 0 : count, "Count", display = display.data_window)
plotchar(cond)
plotchar(trigger, "", "O", color = color.red)
```
