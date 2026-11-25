---
title: "User-defined functions: Scope of a function call (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Scope of a function call (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-19.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Scope of a function call (cont. 1).

## Scope of a function call (cont. 1)

```
//@version=6
indicator("Independent call scopes demo")

//@function Accumulates the values from a `source` series across executions.
//          Each written call to this function defines a *separate* scope with unique versions of `source` and `total`.
accumulate(float source) =>
    //@variable A *persistent* variable declared on only one bar, initialized with a value of 0.
    var float total = 0.0
    // Add the `source` value to `total` and return the variable's new value.
    total += source

// Use two calls to `accumulate()` with the same `source` argument inside a ternary expression.
// Each call has its own version of `total`, which updates only on bars where the script *evaluates* that call.
// These two calls thus return **different** results, because the script does not evaluate both of them on the
// *same* number of bars.
float altCallSeries = bar_index % 3 == 0 ? accumulate(1) : accumulate(1)

plot(altCallSeries, "Alternating call results", color.purple, 3)
```

Note that:
- The total variable and its assigned value persist across bars because the variable declaration includes the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword. See the [Declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section of the [Variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) page to learn more.

Both accumulate() calls in this script might seem identical. However, each one has a separate scope with distinct versions of the source parameter and the total variable. The first call does not affect the second, and vice versa. As shown below, the script’s plotted value decreases on every third bar before increasing again on subsequent bars. This behavior occurs because each accumulate() call’s version of total increases its value only on bars where the script evaluates that call, and the script evaluates the first call on about half as many bars as the second:

## Scope of a function call (cont. 2)

It is crucial to emphasize that each function call written in the source code has one unique scope created from the function’s definition. Repeated evaluations of the same written call do not create additional scopes with separate local variables and history. For example, a function call written in the body of a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) performs calculations using the same local series on every iteration; it does not calculate on different versions of those series for each separate iteration.

The following script demonstrates this behavior. The source code includes two written calls to our previous accumulate() function. The script evaluates the first call in the global scope, and the second inside the body of a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that performs 10 iterations per execution. It then plots the results of both calls in a separate pane:
