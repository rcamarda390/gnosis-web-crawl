---
title: "pine-script-docs errors--CE10101: Implicitly testing for ​na​ values"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10101
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10101: Implicitly testing for ​na​ values."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10101.md
---

# pine-script-docs errors--CE10101

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10101 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10101: Implicitly testing for ​na​ values.

## Implicitly testing for ​na​ values

Values or references of most types can be [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), which means undefined. Programmers sometimes tested for [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) in Pine v5 and earlier versions by using implicit “bool” casting behaviors in conditional logic. Such logic does not compile in Pine v6. Furthermore, such tests do not distinguish between numeric values that are [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) or 0.

Programmers can explicitly test for [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) instances of most available types and retrieve a “bool” result by using the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na) function. A call to the function returns true if its argument is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), and false otherwise.

TipIt is often useful for an expression to return true instead of false if the tested value is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). To achieve this effect, use the [not](https://www.tradingview.com/pine-script-reference/v6/#kw_not) operator on the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na) call’s result.

Consider the following script, which tries to use the result of a [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivothigh) function call to control an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement. The call returns a “float” price value if it confirms a pivot high point, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if no pivot high is confirmed. This script does not compile, because the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement cannot use a “float” value or any [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value as a condition:

## Implicitly testing for ​na​ values (cont. 1)

```
//@version=6
indicator("Invalid test for `na` demo", overlay = true)

//@variable Holds a non-na price value ("series float") if a pivot high is detected, and `na` otherwise.
pivot = ta.pivothigh(10, 10)

// This code causes the error. The `if` statement requires a "bool" condition. It can't use a "float" value.
// It also cannot use `na` in any case because "bool" values are never `na`.
if pivot
    label.new(bar_index[10], pivot, "Pivot High")
```

We can resolve the error and achieve our script’s intended result by replacing pivot in the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement with the expression not na(pivot), which returns true if the variable’s value is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), and false otherwise. For example:

```
//@version=6
indicator("Valid test for `na` demo", overlay = true)

//@variable Holds a non-na price value ("series float") if a pivot high is detected, and `na` otherwise.
pivot = ta.pivothigh(10, 10)

// This code does not cause the error, because the expression used as the condition returns a "bool" result.
if not na(pivot)
    label.new(bar_index[10], pivot, "Pivot High")
```

[

Previous

#### Overview](/pine-script-docs/errors/overview)[

Next

#### CE10117](/pine-script-docs/errors/CE10117)

## On this page[

- The condition of the “X” statement must evaluate to a “bool” value](#the-condition-of-the-x-statement-must-evaluate-to-a-bool-value)[
- Using numeric conditions](#using-numeric-conditions)[
- Implicitly testing for na values](#implicitly-testing-for-na-values)
