---
title: "Operators: ​?:​ ternary operator"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Operators: ​?:​ ternary operator."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-4.md
---

# Operators

> Source: https://www.tradingview.com/pine-script-docs/language/operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Operators: ​?:​ ternary operator.

## ​?:​ ternary operator

The [?:](https://www.tradingview.com/pine-script-reference/v6/#op_%7Bquestion%7D%7Bcolon%7D) ternary operator is used to create expressions of the form:

```
condition ? valueWhenConditionIsTrue : valueWhenConditionIsFalse
```

The ternary operator returns a result that depends on the value of condition. If it is true, then it returns valueWhenConditionIsTrue. Otherwise, if condition is false, then it returns valueWhenConditionIsFalse.

A combination of ternary expressions can be used to achieve the same effect as a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure, e.g.:

```
timeframe.isintraday ? color.red : timeframe.isdaily ? color.green : timeframe.ismonthly ? color.blue : na
```

The example is calculated from left to right:
- If [timeframe.isintraday](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe%7Bdot%7Disintraday) is true, then color.red is returned. If it is false, then [timeframe.isdaily](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe%7Bdot%7Disdaily) is evaluated.
- If [timeframe.isdaily](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe%7Bdot%7Disdaily) is true, then color.green is returned. If it is false, then [timeframe.ismonthly](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe%7Bdot%7Dismonthly) is evaluated.
- If [timeframe.ismonthly](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe%7Bdot%7Dismonthly) is true, then color.blue is returned, otherwise [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) is returned.

Note that, in contrast to [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), the ternary operator does not create [local scopes](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md).

## ​[]​ history-referencing operator

It is possible to refer to past values of [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) using the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) history-referencing operator. Past values are values a variable had on bars preceding the bar where the script is currently executing — the current bar. See the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page for more information about the way scripts are executed on bars.

The [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator is used after a variable, expression or function call. The value used inside the square brackets of the operator is the offset in the past we want to refer to. To refer to the value of the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) built-in variable two bars away from the current bar, one would use volume[2].

Because series grow dynamically, as the script calculates on successive bars, a constant historical offset refers to different bars. Let’s see how the value returned by the same offset is dynamic, and why series are very different from arrays. In Pine Script, the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable, or close[0] which is equivalent, holds the value of the current bar's “close”. If your code is now executing on the third bar of the dataset (the set of all bars on your chart), close will contain the price at the close of that bar, close[1] will contain the price at the close of the preceding bar (the dataset's second bar), and close[2], the first bar. close[3] will return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) because no bar exists in that position, and thus its value is not available.
