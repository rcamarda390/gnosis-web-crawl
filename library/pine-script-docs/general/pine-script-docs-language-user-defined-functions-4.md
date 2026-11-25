---
title: "User-defined functions: Single-line functions (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Single-line functions (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-5.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Single-line functions (cont. 2).

## Single-line functions (cont. 2)

For example, the following script contains a zScore() function defined in single-line format. The function computes the [z-score](https://en.wikipedia.org/wiki/Standard_score) of a source series over length bars. Its body declares two variables, mean and sd, to hold the average and standard deviation of the series. The final expression in the body uses these variables to calculate the function’s returned value. On each bar, the script calls the zScore() function using [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) as the source argument and 20 as the length argument, then plots the result:

```
//@version=6
indicator("Single-line function with more than one statement demo")

//@function Calculates the z-score of a `source` series over `length` bars.
zScore(float source, int length) => mean = ta.sma(source, length), sd = ta.stdev(source, length), (source - mean) / sd

//@variable The 20-bar z-score of `close` values.
float osc = zScore(close, 20)

// Plot the `osc` series as color-coded columns.
plot(osc, "Z-score", osc > 0 ? color.green : color.red, style = plot.style_columns)
```

## Single-line functions (cont. 3)

Note that:
- The source parameter requires an “int” or “float” value because its declaration includes the [float](https://www.tradingview.com/pine-script-reference/v6/#type_float) keyword. The length parameter requires an “int” value because its declaration uses the [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) keyword. See the [Declaring parameter types](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) section to learn more.
- The //@variable and //@function comments are [annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) that document identifiers in the code. The //@function annotation provides documentation for the zScore() function. Users can hover over the function’s name in the Pine Editor, or write a function call, to view the annotation’s formatted text in a pop-up window. See the [Documenting functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) section for more information.

TipAlthough it is possible to write single-line functions containing multiple statements, as shown above, using the [multiline](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) format is often preferred for readability. Programmers can list the statements on separate lines and add comments for each one.

## Multiline functions

A multiline function defines its body using a block of code following the header line. The general syntax is as follows:

```

<functionHeader> =>

    [statements]

    …

    <returnExpression>
```

Where:
- functionHeader declares the function’s name and parameters. See the [Structure and syntax](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) section above to learn the syntax for function headers.
- statements is an optional block of statements and expressions that the function evaluates before returning a result. Single lines in the body can also contain multiple statements separated by commas.
- returnExpression is the final statement, expression, variable, or tuple at the end of the body. Each call to the function returns the result of this code. If the end of the function’s body is a comma-separated list of statements or expressions, returnExpression is the code at the end of that list. If the final statement is a [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) or [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), the function returns that structure’s result.
- Each line of code following the function’s header has an indentation of four spaces or a tab, signifying that it belongs to the function’s scope. The function’s body ends on the final indented line; all non-indented code following the definition belongs to the global scope.

The multiline format is well-suited for defining functions that perform multiple tasks. Programmers can organize all the function’s statements across different lines and document them with comments for readability.
