---
title: "User-defined functions: Function scopes (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Function scopes (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-18.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Function scopes (cont. 3).

## Function scopes (cont. 3)

```
//@version=6
indicator("Cannot modify global variables demo")

//@variable A global variable to hold a counter value.
var int counter = 0

//@function Attempts to use `+=` to increment the global `counter` value by the value of `amountToAdd`.
//          This definition causes an error, because global variables cannot be modified
//          during the execution of a user-defined function call.
increment(int amountToAdd = 1) =>
    counter += amountToAdd

plot(increment())
```

TipIt is possible to modify the data accessed by a global variable from inside a function’s scope if that variable is of a [reference type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), such as a [collection type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Instead of reassigning the variable, the script can use setter functions or field reassignments, depending on the type, to modify the object that the variable refers to. For examples of this advanced technique, see the [Extracting data from local scopes](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) page and the scope-related sections of the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [Matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and [Maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) pages.

## Scope of a function call

A function’s definition acts as a template for each function call. Every call written in the source code establishes a separate local scope using that definition. The parameters, variables, and expressions created for each function call are unique to that call, and they leave independent historical trails in the script’s [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). Because each written call has a separate scope, with an independent history, no two calls to the same function directly affect each other.

For example, the script below contains a user-defined function named accumulate(). The function’s structure declares a persistent variable named total with an initial value of 0, then adds the value of its source parameter to that variable and returns the result. The script uses two separate accumulate() calls inside a [ternary operation](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md), and then plots the result returned by that expression. The operation triggers the first written call on every third bar, and the second on all other bars. Both calls use a value of 1 as their source argument:
