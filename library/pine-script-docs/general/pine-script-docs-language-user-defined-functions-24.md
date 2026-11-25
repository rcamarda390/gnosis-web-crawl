---
title: "User-defined functions: No global-only built-in function calls"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: No global-only built-in function calls."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-25.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: No global-only built-in function calls.

## No global-only built-in function calls

The body of a user-defined function can contain calls to most other functions or [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), or previously defined [overloads](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) with the same function name. However, a function cannot use calls to the following built-in functions inside its scope:
- Declaration statements: [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), and [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library).
- Plot-related functions: [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot), [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline), [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill), [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), [plotarrow()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotarrow), [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar), [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle), [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor), [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor), and [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition).

Global variables can be assigned values returned by functions in order to be used in calls to the above functions. However, the calls to these functions are allowed only in the script’s [global scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md), outside the operands of [ternary operations](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or other conditional expressions.

## Consistent types for each call

Each written call to a user-defined function must have consistent parameter types and return types during each evaluation of that call. The call cannot accept varying argument types throughout the script’s runtime, nor can it change its return type. Similar limitations also apply to other structures and expressions, including [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), and ternary operations.

## Cannot modify global variables or parameters

The body of a user-defined function cannot use the reassignment or compound assignment [operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) to modify variables declared in the global scope. Likewise, it cannot use these operators to reassign function parameters. The value or reference assigned to a global variable or the parameter of a function call cannot change while the script evaluates the call. See the [Function scopes](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) section for an example.
