---
title: "User-defined functions: Scope of a function call (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Scope of a function call (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-20.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Scope of a function call (cont. 3).

## Scope of a function call (cont. 3)

```
//@version=6
indicator("Written call scopes in structures demo")

//@function Accumulates the values from a `source` series across executions.
//          Each written call to this function defines a **separate** scope with unique versions of `source` and `total`.
accumulate(float source) =>
    //@variable A *persistent* variable declared on only one bar, initialized with a value of 0.
    var float total = 0.0
    // Add the `source` value to `total` and return the variable's new value.
    total += source

//@variable Holds the result of evaluating `accumulate(1)` in the global scope. The value increases by *one* on each bar.
float globalCallRes = accumulate(1)

//@variable Initialized with `na`, then reassigned the result of an `accumulate()` call within a loop.
float loopedCallRes = na

for _ = 1 to 10
    // Reassign the `loopedCallRes` variable using the result of `accumulate(1)`.
    // This written call establishes **one** new scope with a unique version of the `total` variable.
    // The script evaluates that scope on every loop iteration, thus adding 1 to the *same* version of `total`
    // *10 times* per bar.
    loopedCallRes := accumulate(1)

// Plot the results of global and looped calls for comparison.
plot(globalCallRes, "Global call result", color.teal, 3)
plot(loopedCallRes, "Looped call result", color.red,  3)
```

A newcomer to Pine might expect the results of both accumulate() calls to be equal. However, the result of the call inside the loop is 10 times that of the call evaluated in the global scope. This difference occurs because the call written in the loop does not have separate scopes for each iteration; every evaluation of that call modifies the same version of the persistent total variable. Consequently, the value returned by the loop’s accumulate() call increases by 10 instead of one on each bar:

## Scope of a function call (cont. 4)

Note that:
- Both accumulate() calls return the same result if we remove [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) from the total variable declaration. Without the keyword, each call’s version of the total variable no longer persists. Instead, every evaluation of the call re-declares the variable and initializes it to 0 before adding the value of the source argument.

## Function overloading

Function overloads are unique versions of a function that share the same name but differ in their required [parameter types](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md). Overloading enables function calls using the same identifier to perform different tasks based on their specified arguments. Programmers often write overloads to group similar calculations for specific types under a single function name, offering a convenient alternative to defining several related functions with unique names.

In Pine Script, a function overload is valid only if its definition satisfies one of the following conditions:
- It has a different number of required parameters (parameters without default arguments) than that of any other defined overload.
- It has the same number of required parameters as another overload, but at least one required parameter has a different [qualified type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) than the one declared at the same position in the other overload’s header.

The following code block defines three overloads of a custom negate() function. Each overload has a different parameter type and performs a distinct task. The first overload uses the [-](https://www.tradingview.com/pine-script-reference/v6/#op_-) operator to negate a “float” or “int” value; the second uses the [not](https://www.tradingview.com/pine-script-reference/v6/#kw_not) operator to negate a “bool” value; and the third calculates the sRGB negative of a “color” value using the built-in color.*() functions:
