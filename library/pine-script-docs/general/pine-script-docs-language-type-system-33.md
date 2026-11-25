---
title: "Type system: Type casting (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Type casting (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-34.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Type casting (cont. 2).

## Type casting (cont. 2)

This error tells us that the code uses a “float” value where an “int” value is required. There is no automatic rule to cast “float” to “int”, so we must resolve the error manually. In this version of the code, we used the [int()](https://www.tradingview.com/pine-script-reference/v6/#fun_int) function to cast the “float” value of the LENGTH variable to the “int” type in the [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) call. Now, the script compiles successfully:

```
//@version=6
indicator("Explicit casting demo")

//@variable Holds a "const float" value intended for use in the `length` argument of `ta.sma()`.
float LENGTH = 10.0

// This line does not cause an error, because the `int()` function converts the `length` argument's type to "const int".
float sma = ta.sma(close, length = int(LENGTH))

plot(sma)
```

Note that:
- The [int()](https://www.tradingview.com/pine-script-reference/v6/#fun_int) function removes all fractional information from a “float” value without rounding. For instance, a call such as int(10.5) returns a value of 10, not 11. To round a “float” value to the nearest whole number before converting it to “int”, use [math.round()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.round).

For most available types, explicit type casting is useful when defining variables that have initial [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values or references, as explained in the previous section, [na value](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

For example, a script can declare a variable that holds an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) reference of the [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) type in either of the following, equivalent ways:

## Type casting (cont. 3)

```
// Explicitly specify that the variable can reference `label` objects.
label myLabel = na

// Explicitly cast the `na` instance to the `label` type, causing `myLabel` to inherit the type.
myLabel = label(na)
```

## Tuples

A tuple is a comma-separated list of expressions or identifiers enclosed in square brackets (e.g., [expr1, expr2, expr3]). If a structure that creates a local scope, such as a function, [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), or [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), returns more than one result, the code lists the expressions for all the results in the form of a tuple at the end of the structure’s local block.

For example, the following [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) returns a tuple containing two values. The first item in the tuple is the sum of the function’s a and b arguments, and the second is the product of those two values:

```
//@function Calculates the sum and product of two "float" values.
calcSumAndProduct(float a, float b) =>
    //@variable The sum of `a` and `b`.
    float sum = a + b
    //@variable The product of `a` and `b`.
    float product = a * b
    // Return a tuple containing the `sum` and `product` values.
    [sum, product]
```

When calling this function later in the code, the script must use a [tuple declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) to declare one new variable for each value returned by the function to use its data. For example, the hlSum and hlProduct variables in the following tuple declaration hold the sum and product values returned by a calcSumAndProduct() call:

```
// Declare a tuple containing a variable for each value returned by the `calcSumAndProduct()` call.
[hlSum, hlProduct] = calcSumAndProduct(high, low)
```

Note that:
- In contrast to individual [variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), tuple declarations do not support [type keywords](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). The compiler automatically determines the type of each variable in a declared tuple.
