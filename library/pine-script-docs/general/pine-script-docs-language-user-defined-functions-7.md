---
title: "User-defined functions: Functions that return multiple results (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Functions that return multiple results (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-8.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Functions that return multiple results (cont. 2).

## Functions that return multiple results (cont. 2)

```
//@version=6
indicator("Using `_` in a tuple declaration demo")

//@function Returns a tuple containing the sum and difference between the `val1` and `val2` values, respectively.
sumDiff(float val1, float val2) =>
    [val1 + val2, val1 - val2]

// Declare a tuple with `_` as the first identifier, meaning the first item returned by `sumDiff()` (the sum) is
// inaccessible to the script.
[_, diff] = sumDiff(math.random(), math.random())

// The first `plot()` call now causes an error, because all `_` variables are *not usable* in a script's calculations.
plot(_,    "Sum",        color.teal,   3)
plot(diff, "Difference", color.maroon, 3)
```

NoteThe items in a function’s returned tuple can have different [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). However, functions cannot return multiple results with different [type qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Therefore, all items in a returned tuple automatically inherit the same qualifier. If the tuple does not rely on a “series” value, all the items in the tuple typically inherit the “simple” qualifier. Otherwise, all items inherit the “series” qualifier. See the [Tuples](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page for an example.

## Declaring parameter types

User-defined function definitions can prefix each parameter declaration with type and qualifier keywords, enabling strict control over the qualified types that a script can pass to the parameter in any function call. If a declaration does not include these keywords, the compiler automatically determines the parameter’s qualified type based on its arguments and the function’s structure.

The sections below explain how type and qualifier keywords affect the behavior of function parameters. For detailed information about Pine’s types and qualifiers, refer to the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page.

## Type keywords

Parameter declarations prefixed by type keywords – such as [int](https://www.tradingview.com/pine-script-reference/v6/#type_int), [float](https://www.tradingview.com/pine-script-reference/v6/#type_float), [string](https://www.tradingview.com/pine-script-reference/v6/#type_string), or [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) – declare the [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of data that the parameters represent in any function call. If a parameter declaration includes a type keyword, it accepts only arguments of that type, or arguments that Pine can automatically [cast](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to that type.

If a function parameter does not have a type keyword in its declaration, its type is initially undefined. In each separate call to the function, the parameter automatically inherits the same type as its specified argument. In other words, the parameter can take on any type, except for [void](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), depending on the function call.

The following example demonstrates this behavior. The user-defined pass() function in the script below returns the value of the source parameter without performing additional calculations. The parameter’s declaration does not include a type keyword. The script executes five calls to the function with different argument types and then uses their results in code that accepts those types. This script compiles successfully, because each call’s version of the source parameter inherits its argument’s type:
