---
title: "pine-script-docs errors--CW10003: The function “X” should be called on each calculation for consistency. It is recommend"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CW10003
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CW10003: The function “X” should be called on each calculation for consistency. It is recommend."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003-3.md
---

# pine-script-docs errors--CW10003

> Source: https://www.tradingview.com/pine-script-docs/errors/CW10003 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CW10003: The function “X” should be called on each calculation for consistency. It is recommend.

## The function “X” should be called on each calculation for consistency. It is recommended to extract the call from this scope. (cont. 2)

```
//@version=6
indicator("Conditional history-dependent call demo")

//@function  Returns the last saved value of the `source` parameter as of the previous bar.
//
//           This function requires one execution on each bar's close for consistent results, because it uses the
//           `[]` operator to access past values from its `source` series.
//
//           If a written call does not execute on a bar, nothing is saved to the time series, and the `[]`
//           operator cannot consistently retrieve a value corresponding to only one bar back.
previousValue(source) => source[1]

//@variable Stores the result from calling `previousValue()` once every three bars, and `na` on other bars.
float pastValue = na

if bar_index % 3 == 0
    // The `previousValue()` call below causes the warning.
    // The call's `source` series contains only `bar_index` values for each third bar, and not other bars.
    // Therefore, the `source[1]` expression executed by the call does not retrieve the `bar_index` value from one bar back.
    // Instead, it retrieves the value from *three* bars back, because that's the last bar on which the call executed.
    pastValue := previousValue(source = bar_index)

// Plot the result alongside the bar index.
plot(bar_index, "Bar index")
plot(pastValue, "Previous value from local call", chart.fg_color, 5, plot.style_circles)
```

Note that:
- This script has the same behaviors we describe below if it uses the statement float pastValue = bar_index % 3 == 0 ? previousValue(source = bar_index) : na instead of the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure.
- The compiler displays the warning on line 21, where the local previousValue() call occurs, to inform the user that the call might cause inconsistent results.

## The function “X” should be called on each calculation for consistency. It is recommended to extract the call from this scope. (cont. 3)

If the conditions that control the executions of a function call vary, the historical references in the [call’s scope](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) access data from a varying number of bars back, even if the specified offset is a constant. This behavior is a common cause of unexpected results. For example, in the following script version, we changed the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure’s condition to close > open. With this change, the plotted results now show the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value from an inconsistent number of bars back, because the previousValue() call builds a series of source data for only the bars whose closing price exceeds their opening price:
