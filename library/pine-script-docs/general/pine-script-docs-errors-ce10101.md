---
title: "pine-script-docs errors--CE10101"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10101
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10101."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10101-2.md
---

# pine-script-docs errors--CE10101

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10101 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10101.

[User Manual](https://www.tradingview.com/pine-script-docs)/[Errors and warnings](by-subject/pine-script-docs/general/pine-script-docs-errors-overview.md)/CE10101

## The condition of the “X” statement must evaluate to a “bool” value

This compilation error occurs if one or more of the conditions that control the flow of a [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) (an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) or [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) statement) returns a value that is not of the [“bool” type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). These structures cannot use values other than true and false as conditions.

The following sections explain the usual causes of this error and the typical solutions.

TipA similar restriction also applies to the [ternary operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md): its first operand must be a “bool” value. Using a value of another [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) causes a different error, but the solutions to fix that error are the same as those below.

## Using numeric conditions

In some programming languages, including earlier versions of Pine Script® up to v5, numeric values of the “int” and “float” types are implicitly converted to true or false when the script passes them to expressions that require “bool” values. The typical rules for such conversions are as follows:
- A value of 0, 0.0, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) converts to false.
- Any other nonzero, non-na value converts to true.

Although this logic might offer a marginal amount of convenience for experienced programmers in some rare cases, it can also easily lead to unintended results. Therefore, as of v6, Pine Script no longer implicitly casts numeric values to “bool” values in operations or function calls.

To work around this limitation, programmers can do either of the following:
- Use the [bool()](https://www.tradingview.com/pine-script-reference/v6/#fun_bool) function to explicitly cast “int” or “float” values to the “bool” type based on the above rules.
- Write conditional expressions that compare numeric values and return “bool” results.

For example, the script below does not compile because it attempts to use the newMonth variable, which holds a “series int” value, as the condition in an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement:

```
//@version=6
indicator("Invalid numeric condition demo")

//@variable Holds the one-bar change in the value of the `month` variable ("series int").
//          The value is nonzero only on bars where the month changed in the exchange time zone.
newMonth = ta.change(month)

// This code causes the error. The `if` statement requires "bool" conditions for its control criteria.
// It cannot accept an "int" value or a value of any other type.
if newMonth
    label.new(bar_index, high, "New month started")
```

## Using numeric conditions (cont. 1)

To resolve the error, we can pass the newMonth variable to a [bool()](https://www.tradingview.com/pine-script-reference/v6/#fun_bool) function call, and then use that call’s “series bool” result as the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement’s condition. For example:

```
//@version=6
indicator("Explicitly casting a numeric condition demo")

//@variable Holds the one-bar change in the value of the `month` variable ("series int").
//          The value is nonzero only on bars where the month changed in the exchange time zone.
newMonth = ta.change(month)

// This code does not cause the error. The `bool()` call casts the `newMonth` value to the "bool" type.
// The call returns `true` if the variable's value is a nonzero number, and `false` otherwise.
if bool(newMonth)
    label.new(bar_index, high, "New month started")
```

Note that:
- The [bool()](https://www.tradingview.com/pine-script-reference/v6/#fun_bool) call casts the value retrieved from the variable to true or false, but it does not change the variable’s type to “bool”. The script can still use the newMonth variable in other code that accepts “series int” values.
