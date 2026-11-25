---
title: "Operators: ​=​ assignment operator"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Operators: ​=​ assignment operator."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-6.md
---

# Operators

> Source: https://www.tradingview.com/pine-script-docs/language/operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Operators: ​=​ assignment operator.

## ​=​ assignment operator

The = operator assigns an initial value or reference to a declared variable. It means this is a new variable, and it starts with this value.

These are all valid variable declarations:

```
i = 1
MS_IN_ONE_MINUTE = 1000 * 60
showPlotInput = input.bool(true, "Show plots")
pHi = ta.pivothigh(5, 5)
plotColor = color.green
```

See the [Variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) page for more information on how to declare variables.

## ​:=​ reassignment operator

The := is used to reassign a value to an existing variable. It says use this variable that was declared earlier in my script, and give it a new value.

Variables which have been first declared, then reassigned using :=, are called mutable variables. All the following examples are valid variable reassignments. You will find more information on how [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) works in the section on the [var declaration mode](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md):

```
//@version=6
indicator("", "", true)
// Declare `pHi` and initilize it on the first bar only.
var float pHi = na
// Reassign a value to `pHi`
pHi := nz(ta.pivothigh(5, 5), pHi)
plot(pHi)
```

## ​:=​ reassignment operator (cont. 1)

Note that:
- We declare pHi with this code: var float pHi = na. The [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword tells Pine Script that we only want that variable initialized with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on the dataset's first bar. The float keyword tells the compiler we are declaring a variable of type “float”. This is necessary because, contrary to most cases, the compiler cannot automatically determine the type of the value on the right side of the = sign.
- While the variable declaration will only be executed on the first bar because it uses [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var), the pHi := nz(ta.pivothigh(5, 5), pHi) line will be executed on all the chart's bars. On each bar, it evaluates if the [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dpivothigh) call returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) because that is what the function does when it hasn't found a new pivot. The [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) function is the one doing the “checking for [na](https://www.tradingview.com/pine-script-reference/v6/#var_na)” part. When its first argument (ta.pivothigh(5, 5)) is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), it returns the second argument (pHi) instead of the first. When [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dpivothigh) returns the price point of a newly found pivot, that value is assigned to pHi. When it returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) because no new pivot was found, we assign the previous value of pHi to itself, in effect preserving its previous value.

The output of our script looks like this:

## ​:=​ reassignment operator (cont. 2)

Note that:
- The line preserves its previous value until a new pivot is found.
- Pivots are detected five bars after the pivot actually occurs because our ta.pivothigh(5, 5) call says that we require five lower highs on both sides of a high point for it to be detected as a pivot.

See the [Variable reassignment](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section for more information on how to reassign values to variables.
