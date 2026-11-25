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
  - by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003-5.md
---

# pine-script-docs errors--CW10003

> Source: https://www.tradingview.com/pine-script-docs/errors/CW10003 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CW10003: The function “X” should be called on each calculation for consistency. It is recommend.

## The function “X” should be called on each calculation for consistency. It is recommended to extract the call from this scope. (cont. 6)

The following example executes two calls to [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) – one in the script’s global scope, and the other inside an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure – and then plots the result on the chart. As shown below, the two plots display very different values. The global [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) call executes on each bar, so its source series records values for consecutive bars to use in the resulting 20-bar average. By contrast, the local call does not use consecutive bars in its average. Instead, the call calculates the average of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values from the latest 20 bars on which it executes:

```
//@version=6
indicator("Consistent vs. inconsistent built-in call demo", overlay = true)

//@variable The 20-bar average of consecutive values from the `close` series.
float consistentSMA = ta.sma(source = close, length = 20)

//@variable The average of `close` values over the latest 20 bars where `close > close[1]` returns `true`.
//          On bars where the condition is `false`, the value is `na`.
float inconsistentSMA = if close > close[1]
    // This call causes a warning, and returns a very different result,
    // because it uses inconsistent historical references internally.
    ta.sma(close, 20)

// Plot the two results for comparison.
plot(consistentSMA,   "Consistent SMA",   color.blue,   3)
plot(inconsistentSMA, "Inconsistent SMA", color.orange, 3)
```

TipFor more advanced details about this behavior, refer to the [Time series in scopes](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section of the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page.

## Why this behavior?

This behavior is necessary because forcing a function call to execute once on each bar, regardless of scope, would cause erroneous or unexpected results, especially in functions that produce side effects, such as [drawings](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), and [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), or functions that use persistent variable [declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md).

For example, forcing calls to the [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) function inside an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure to execute on each bar would cause a new label drawing to appear on every bar instead of only when the condition’s value is true. Likewise, forcing a local call to a function that modifies [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) variables to execute once on each bar can cause unintended values to persist in calculations.
