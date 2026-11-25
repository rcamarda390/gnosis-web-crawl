---
title: "Techniques: How can I plot the highest and lowest visible candle values? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I plot the highest and lowest visible candle values? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-5.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I plot the highest and lowest visible candle values? (cont. 1).

## How can I plot the highest and lowest visible candle values? (cont. 1)

```
//@version=6
indicator("Chart's visible high/low", "", true)

import PineCoders/VisibleChart/5 as PCvc

// Calculate the chart's visible high and low prices and their corresponding times.
int x1 = PCvc.highBarTime()
int x2 = PCvc.lowBarTime()
float chartHi = PCvc.high()
float chartLo = PCvc.low()

// Draw lines and labels on the last bar.
if barstate.islast
    line.new(x1, chartHi, x2, chartHi, xloc.bar_time, extend.both, color.lime)
    line.new(x1, chartLo, x2, chartLo, xloc.bar_time, extend.both, color.fuchsia)
    string hiTxt = str.format("{0}\n{1}", str.tostring(chartHi, format.mintick), str.format_time(x1, format = "dd/MM/yy @ HH:mm"))
    string loTxt = str.format("{0}\n{1}", str.tostring(chartLo, format.mintick), str.format_time(x2, format = "dd/MM/yy @ HH:mm"))
    label.new(x1, chartHi, hiTxt, xloc.bar_time, yloc.price, color.new(color.lime, 80),    label.style_label_down, color.lime)
    label.new(x2, chartLo, loTxt, xloc.bar_time, yloc.price, color.new(color.fuchsia, 80), label.style_label_up,   color.fuchsia)
```

Note that:
- Values derived from visible chart variables can change throughout the script’s runtime. To accurately reflect the entire visible range, the script defers drawing the lines until the last bar (using [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islast)).
- Because the visible chart values are defined in the [global scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md), outside the local block defined by [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islast), the functions process the entire dataset before determining the final high and low values.

## How can I plot the highest and lowest visible candle values? (cont. 2)

NoteScripts that use [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.left_visible_bar_time) or [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) recalculate their results on every bar each time the user scrolls or zooms the chart.

For more information, refer to the [VisibleChart](https://www.tradingview.com/script/j7vCseM2-VisibleChart/) library’s documentation.

## How to remember the last time a condition occurred?

Scripts can store the number of bars between the current bar and a bar on which a condition occurred in various ways:
- Using [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince). This built-in function is the simplest way to track the distance from the condition.
- Manually replicating the functionality of [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.barssince) by initializing the distance to zero when the condition occurs, then incrementing it by one on each bar, resetting it if the condition occurs again.
- Saving the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) when the condition occurs, and calculating the difference from the current [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index).

Programmers can then use the number of bars with the [history-referencing operator [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) to retrieve the value of a variable, such as the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), on that bar.

Alternatively, if the script needs only the value itself and not the number of bars, simply save the value each time the condition occurs. This method is more efficient because it avoids referencing the series multiple times throughout its history. This method also reduces the risk of runtime errors in scripts if the size of the historical reference is [too large](https://www.tradingview.com/pine-script-docs/error-messages/#the-requested-historical-offset-x-is-beyond-the-historical-buffers-limit-y).

Here’s a script that demonstrates these methods:
