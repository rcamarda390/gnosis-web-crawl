---
title: "User-defined functions: Single-line functions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Single-line functions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-4.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Single-line functions.

## Single-line functions

A single-line function’s body begins and ends on the same line of code as the header. This format is convenient for defining compact functions that execute only simple statements and do not use [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) or [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md). The syntax to define a single-line function is as follows:

```

<functionHeader> => {statement, }<returnExpression>
```

Where:
- functionHeader declares the function’s name and parameters, as explained in the [previous section](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md).
- statement, in curly brackets, represents zero or more statements or expressions that the function evaluates before returning a result. The function must separate all individual statements in its body with commas.
- returnExpression is the final expression, variable, or [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in the function’s body. Each function call returns the result of evaluating this code.

The following example defines an add() function in single-line format. The function includes two parameters named val1 and val2. The body of the function contains a single [+](https://www.tradingview.com/pine-script-reference/v6/#op_+) operation that adds or [concatenates](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) the parameter values, depending on their [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Each call to the function returns the result of that operation:

```
add(val1, val2) => val1 + val2
```

A script that includes this function definition can call add() with different arguments for val1 and val2. The type of value returned by each call depends on these arguments. For example, the script below executes a few calls to add(), then passes their results to the series, title, and linewidth parameters in a call to [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot):

## Single-line functions (cont. 1)

```
//@version=6
indicator("Simple single-line function demo")

add(val1, val2) => val1 + val2

float  a = add(open, close)              // `open + close`  ("series float")
int    b = add(bar_index, 1)             // `bar_index + 1` ("series int")
int    c = add(2, 3)                     //  5              ("const int")
string d = add(add("Test", " "), "plot") // `"Test plot"`   ("const string")

// Create a plot using the `a`, `b`, `c`, and `d` values.
plot(a / b, title = d, linewidth = c)
```

Note that:
- The val1 and val2 parameters automatically inherit the qualified types of their arguments in each add() call, because the function’s header does not [declare their types](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) using type and qualifier keywords.
- Although the parameters accept arguments of any type, except for [void](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), an add() function call compiles successfully only if the arguments have types that are compatible with the [+](https://www.tradingview.com/pine-script-reference/v6/#op_+) operator, such as “int”, “float”, or “string”. As shown above, if the arguments are numbers (“int” or “float” values), the function performs addition. If they are strings, the function performs concatenation.
- The value returned by each add() call inherits the strongest [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) used in the calculation. The first two calls return “series” results because both use at least one “series” value. In contrast, the other calls return “const” results, because all values in their calculations are constants.

The body of a single-line function can contain a comma-separated list of statements and expressions. Each call to the function evaluates the list from left to right, treating each item as a separate line of code. The call returns the result of evaluating the final expression or statement in the list.
