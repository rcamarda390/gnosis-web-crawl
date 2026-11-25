---
title: "Variable declarations: Tuple declarations"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Tuple declarations."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-7.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Tuple declarations.

## Tuple declarations

Some [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), and function or [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) calls return [tuples](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) containing multiple values or references. To use the data returned from such expressions and structures, programmers must write tuple declarations, which are single statements that declare multiple variables using a tuple format.

The syntax for a tuple declaration is as follows:

```

<tuple_of_identifiers> = <function_call>|<structure>
```

Where:
- The | character represents OR, and all parts enclosed in angle brackets (<>) represent required syntax.
- tuple_of_identifiers represents a comma-separated list of variable names enclosed in square brackets (e.g., [x, y, z]). The tuple must contain one new identifier for each returned value or reference.
- [=](https://www.tradingview.com/pine-script-reference/v6/#op_=) is the [assignment operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). The function_call or structure part to the right of the operator determines the initial data that it assigns to each new variable. function_call refers to a call to a [built-in function](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) or [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), or method, that returns a tuple. Likewise, structure refers to a loop or conditional structure that returns a tuple.

## Tuple declarations (cont. 1)

Some built-in functions in the ta namespace return a tuple instead of a single value. Therefore, scripts must use tuple declarations to create variables that store the data from calls to those functions. For example, the [ta.bb()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.bb) function returns a tuple containing all three values of the [Bollinger Bands](https://www.tradingview.com/support/solutions/43000501840-bollinger-bands-bb/) indicator in the following order: the basis moving average, the upper band, and the lower band. Therefore, a script must use a tuple declaration, such as the following, to declare one new variable for each returned value:

```
// Declares three variables named `bbMiddle`, `bbUpper`, and `bbLower` to hold the values returned by `ta.bb()`.
// `bbMiddle` stores the middle band (SMA), `bbUpper` stores the upper band, and `bbLower` stores the lower band.
[bbMiddle, bbUpper, bbLower] = ta.bb(close, 5, 4)
```

TipFunction signatures displayed by the Pine Editor’s autosuggest feature or the [Reference Manual](https://www.tradingview.com/pine-script-reference/v6/) list return types in square brackets if the function returns a tuple. For instance, the signature for [ta.bb()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.bb) shows the return type [series float, series float, series float], indicating that a call to the function returns a tuple of three “series float” values.

Programmers often use tuples in [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and methods to return multiple values for use later in a script’s calculations. A user-defined function returns a tuple only if the final code in its body is a tuple of expressions.
