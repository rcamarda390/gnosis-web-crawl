---
title: "pine-script-docs errors--CE10117: Replacing unrolled statements with loops (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Replacing unrolled statements with loops (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-16.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Replacing unrolled statements with loops (cont. 3).

## Replacing unrolled statements with loops (cont. 3)

If lengthy unrolled statements cannot be condensed into a loop without affecting their results, try encapsulating the logic in a function and replacing the statements with concise function calls. See the [Encapsulating code in functions](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) section below to learn more.

## Encapsulating code in functions

Function calls in Pine Script are not inlined, meaning the compiler does not replace each function call with a copy of the function’s body during translation, unlike the compilers for some other languages. However, the compiler does typically include tokens for each argument in a function call, including the function’s default arguments. Therefore, the size that each function call contributes to a compiled script often varies with the number of parameters.

Calls to functions with few parameters typically have low impact on the size of the compiled code, unless the arguments are lengthy [constant strings](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md). By contrast, calls to functions with many parameters, or to functions that support an arbitrary number of arguments, can significantly impact a compiled script’s size in some cases. See the [Shrinking or removing embedded data](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) section above for an example.

If a script contains multiple large, repetitive statements or expressions, or calls to functions with many parameters, encapsulating that code in a separate [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) containing as few parameters as possible can help reduce the size of a compiled script.

TipExporting an encapsulating function from a [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) can help further reduce a script’s compiled size. Libraries are compiled separately from the scripts that import them, and Pine Script applies separate limits to imported code. See the [Splitting the script into parts](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) section to learn more.

## Encapsulating code in functions (cont. 1)

The following example script calculates an average Efficiency Ratio across several periods that are powers of two. The script declares a variable with an initial value of 0, then uses nine [addition assignment](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) operations that use the same expressions but different length values. It then divides the value by 9 and plots the result. Each of the repetitive statements in this script contributes multiple tokens to the script’s IL translation. We cannot simplify the script by replacing the statements with a loop, because the [ta.change()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.change) and [math.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.sum) calls require one execution on every bar for correct results:
