---
title: "Execution model: Time series (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Time series (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-27.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Time series (cont. 3).

## Time series (cont. 3)

```
//@version=6
indicator("History referencing in functions demo", overlay = true, behind_chart = false)

//@variable The highest value from the `high` series across the 20 most recent bars.
//          The `ta.highest()` call compares the current `high` to the last 19 committed values.
float highest = ta.highest(high, 20)

// Plot the `highest` series on the chart.
plot(highest, "20-bar high", color.purple, 3)

// Color the background of the last 20 bars, i.e., the bars used by the latest execution's `ta.highest()` call.
bgcolor(color.new(color.blue, 70), show_last = 20, title = "Last 20 bar highlight")
```

Note that:
- The first 19 bars of the chart have a plotted value of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), because the [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest) function call requires the [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) values from the current bar and 19 previous bars to calculate the result.
- All function calls and expressions that do not return “void” leave historical trails in the time series, just like variables. Therefore, scripts can use an expression such as ta.highest(high, 20)[10] to retrieve the 20-bar high from 10 bars back.
- The [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest) function and other functions that access past values from a time series must execute in the global scope for consistent calculations. Time series storage for variables and expressions in local scopes works differently than that for global values. See the [Time series in scopes](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section for more information.

Note

## Time series (cont. 4)

Programmers should not confuse time series with the “series” qualifier. The time series concept describes how Pine’s runtime system stores and retrieves data across successive script executions. In contrast, the “series” qualifier describes variables and expressions whose values can change from bar to bar, such as [open](https://www.tradingview.com/pine-script-reference/v6/#var_open).

To understand this distinction, consider the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) variable, which is of the “simple string” qualified type. The variable’s value cannot change because its qualifier is “simple”, but it still leaves a trail of successive values in the time series. It is possible, though not very useful, to retrieve the value from 10 bars back using an expression such as timeframe.period[10]. The returned value equals the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period) value for all bars with a [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) of 10 and above. However, the expression’s result is “series string”, because the expression returns a different value ([na](https://www.tradingview.com/pine-script-reference/v6/#var_na)) on the first 10 bars.

See the [Qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn more about “series” and other qualifiers.

#### Historical buffers
