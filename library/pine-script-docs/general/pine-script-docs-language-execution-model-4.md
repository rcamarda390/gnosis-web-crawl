---
title: "Execution model: Storing and using data from previous bars"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Storing and using data from previous bars."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-5.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Storing and using data from previous bars.

## Storing and using data from previous bars

As a script runs on a dataset, the states of its variables, function calls, and other expressions are automatically committed (saved) to an internal time series on each bar, creating historical trails of previous bar values that the script can access during its calculations on the current bar. The script can use these previous values by doing either of the following:
- Using the [ [] history-referencing operator](/pine-script-docs/language/operators/#-history-referencing-operator). The number in the square brackets represents how many bars back from the current bar the script looks to retrieve a past value. For instance, close[1] retrieves the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value from one bar before the current bar, and close[100] retrieves the value from 100 bars back.
- Calling the [built-in functions](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) that calculate on past values internally, such as ta.*() functions. For instance, ta.change(close, 10) calculates the difference between the current value of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) and its value from 10 bars back.

The example below uses both of the above techniques to perform calculations based on data from previous bars. The script calculates a series of bar-by-bar price returns and plots the result as color-coded columns. It declares two global variables on each bar: priceReturn for the calculated returns, and returnColor for the plot’s color. The priceReturn value is the result of dividing the current one-bar change in closing prices (ta.change(close, 1)) by the previous bar’s closing price (close[1]). The returnColor value is [color.teal](https://www.tradingview.com/pine-script-reference/v6/#const_color.teal) if the current value of priceReturn is higher than the value from the previous bar (priceReturn[1]), and [color.maroon](https://www.tradingview.com/pine-script-reference/v6/#const_color.maroon) otherwise:

## Storing and using data from previous bars (cont. 1)

```
//@version=6
indicator("Storing and using data from previous bars demo")

//@variable The one-bar price return, based on the current and *previous* bars' `close` values.
//          This variable's final value on each bar automatically becomes part of the internal time series.
float priceReturn = ta.change(close, 1) / close[1]

//@variable Is `color.teal` if the `priceReturn` value is above the value on the previous bar; `color.maroon` otherwise.
color returnColor = priceReturn > priceReturn[1] ? color.teal : color.maroon

// Plot the current `priceReturn` value as a column, colored using the value of `returnColor`.
plot(priceReturn, "Price return", returnColor, 1, plot.style_columns)
```

Note that:
- This script does not plot a column on bar 0 (the first bar). The priceReturn value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on that bar, because there is no previous bar available for the script to reference at that point.

NoticeFor consistency, use historical references only on variables or expressions that the script evaluates on every bar, in the global scope. A script that references the history of variables or expressions defined in local scopes – such as the code inside an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement – can cause unintended results. The compiler warns users about this behavior directly inside the Pine Editor. For advanced details on this behavior, see the [Time series in scopes](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section.
