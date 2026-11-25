---
title: "Variable declarations: Declaration modes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Declaration modes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-26.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Declaration modes.

## Declaration modes

A variable’s declaration mode defines whether and how the variable and its data persist across script executions. By default, declared variables do not persist beyond a single execution; the script declares and initializes them anew during every execution of their [scopes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md).

Programmers can override this behavior and specify an alternative mode in a [single-variable declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) by including the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword in the statement:
-

If the declaration includes the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword, the resulting variable persists across bars after the first execution of its scope on a bar’s closing tick. After initialization on a closing tick, the variable remains initialized and preserves any data changes that occur on the close of each subsequent bar. However, it does not preserve any changes that occur on a bar before the bar’s closing tick.
-

If the declaration includes the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword, the resulting variable persists across every execution. The variable remains initialized after the first execution of its scope, even if that execution occurs before the bar’s closing tick. After initialization, the variable preserves all changes that occur on any execution, including on those for the incoming ticks of open [realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md).

## Declaration modes (cont. 1)

TipThe sections below provide detailed explanations of the [default](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), and [varip](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) declaration modes. Understanding this information requires some prior knowledge of Pine’s [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Therefore, we recommend reviewing [the basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) of the execution model, reading about the available [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and then coming back to this part to learn more about each declaration mode.

## Default

If a script declares a variable without using the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword, it declares and initializes that variable anew during every execution of the variable’s [scope](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md). In other words, the variable resets and holds a new value or reference on each new execution, without preserving the data stored during the scope executions on previous bars or ticks.

Note[Tuple declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) do not support extra keywords. Therefore, all variables created by a tuple declaration always use the default declaration mode.

The following example demonstrates the default declaration behavior. The script declares a variable named count with an initial value of 0, then uses the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator to increase its value by one and plots the result. Because the variable declaration does not include the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword, the script reinitializes the variable with a value of 0 on every execution. Therefore, the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operation [reassigns](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) a constant value of 1 to the variable across the entire dataset:
