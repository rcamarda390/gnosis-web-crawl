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
  - by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003-4.md
---

# pine-script-docs errors--CW10003

> Source: https://www.tradingview.com/pine-script-docs/errors/CW10003 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CW10003: The function “X” should be called on each calculation for consistency. It is recommend.

## The function “X” should be called on each calculation for consistency. It is recommended to extract the call from this scope. (cont. 4)

```
//@version=6
indicator("History-dependent call across varying intervals demo")

//@function  Returns the last saved value of the `source` parameter as of the previous bar.
//
//           This function requires one execution on each bar's close for consistent results, because it uses the
//           `[]` operator to access past values from its `source` series.
//
//           If a written call does not execute on a bar, nothing is saved to the time series, and the `[]`
//           operator cannot consistently retrieve a value corresponding to only one bar back.
previousValue(source) => source[1]

//@variable Stores the result from calling `previousValue()` on bars that close above the opening price.
float pastValue = na

if close > open
    // The `previousValue()` call below causes the warning.
    // The call's `source` series contains `bar_index` values only for bars whose close exceeds their open.
    // The bars back that the `source[1]` expression represents *varies* in this case.
    pastValue := previousValue(source = bar_index)

// Plot the result alongside the bar index.
plot(bar_index, "Bar index")
plot(pastValue, "Previous value from local call", chart.fg_color, 5, plot.style_circles)
```

To ensure that the previousValue() call consistently returns a value from one bar back, regardless of conditions, we must move the call to the global scope, outside conditional expressions, so that its source series stores values for consecutive bars.

For example, this script version executes the previousValue() call in the global scope and [reassigns](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) the result to the pastValue variable inside the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure. Now, on bars where the plot appears, the result consistently shows the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value from one bar back:

## The function “X” should be called on each calculation for consistency. It is recommended to extract the call from this scope. (cont. 5)

```
//@version=6
indicator("Consistent history-dependent call demo")

//@function  Returns the last saved value of the `source` parameter as of the previous bar.
//
//           This function requires one execution on each bar's close for consistent results, because it uses the
//           `[]` operator to access past values from its `source` series.
//
//           If a written call does not execute on a bar, nothing is saved to the time series, and the `[]`
//           operator cannot consistently retrieve a value corresponding to only one bar back.
previousValue(source) => source[1]

//@variable Stores the previous bar's `bar_index` value if `close > open`, and `na` otherwise.
float pastValue = na

//@variable Stores the previous bar's `bar_index` value on each bar.
//          This call executes on each bar, so its history stores consecutive past values.
float globalPrev = previousValue(source = bar_index)

if close > open
    // This code does not cause a warning.
    // Reassigning the call's result to another variable does not change the call's behavior.
    pastValue := globalPrev

// Plot the result alongside the bar index.
plot(bar_index, "Bar index")
plot(pastValue, "Previous value from global call", chart.fg_color, 5, plot.style_circles)
```

Inconsistent time series storage can significantly change the results from calls to [built-in functions](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) that reference history internally, such as those in the ta namespace. For instance, the [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) function calculates the average of a specified number of recent values from a series. If a script does not execute a call to this function once on every bar’s closing tick, the call builds an inconsistent history for its calculations, and its results can change significantly.
