---
title: "pine-script-docs errors--CW10003"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CW10003
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CW10003."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003-2.md
---

# pine-script-docs errors--CW10003

> Source: https://www.tradingview.com/pine-script-docs/errors/CW10003 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CW10003.

[User Manual](https://www.tradingview.com/pine-script-docs)/[Errors and warnings](by-subject/pine-script-docs/general/pine-script-docs-errors-overview.md)/CW10003

## The function “X” should be called on each calculation for consistency. It is recommended to extract the call from this scope.

This compiler warning occurs if a call to a [built-in function](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) or [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) (or [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md)) inside a [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) or [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) retrieves data from its calculations on past bars by using the [ [] history-referencing operator](/pine-script-docs/language/operators/#-history-referencing-operator) or other functions that rely on history internally. History-dependent function calls that execute either conditionally or iteratively can cause unintended results. A similar warning also occurs if a [ternary](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or [and](https://www.tradingview.com/pine-script-reference/v6/#kw_and)/[or](https://www.tradingview.com/pine-script-reference/v6/#kw_or) operation executes a history-dependent function call conditionally.

As a script runs a dataset, Pine’s runtime system successively commits (saves) the data for the script’s variables and expressions on each closed bar to internal [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) structures. For the system to save consistent time series data for a function call, the call must execute once on each bar’s close. If the call does not execute on each bar, or if it executes more than once on some bars, the time series for the call contains an inconsistent history of past data.

This behavior affects the results of history-referencing operations that access the history of a function call’s parameters, variables, or expressions. To ensure consistent historical references in a function call, move the call to the script’s global scope and outside conditional expressions.

## The function “X” should be called on each calculation for consistency. It is recommended to extract the call from this scope. (cont. 1)

NoteReferencing the history of a local variable declared inside conditional structures or loops causes a slightly different compiler warning, but the solution is similar. Move the [variable declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) to the global scope to ensure consistent history-referencing operations on that variable.

For example, the following script defines a previousValue() function that uses the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator with an offset of 1 to access the last saved value of its source parameter as of the previous bar. The script calls the function once every three bars in an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure to retrieve a past value of the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) variable and plots the result on the chart. Because the call executes only on each third bar, its source series contains data for only those bars. Consequently, the source[1] expression does not retrieve a value from one bar back in this case; it retrieves the source value for the last bar on which the call executed – three bars ago:
