---
title: "User-defined functions: Type keywords (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Type keywords (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-9.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Type keywords (cont. 1).

## Type keywords (cont. 1)

```
//@version=6
indicator("Undefined parameter types demo")

//@function Returns the value of the `source` argument without modification.
//          Each written call to the function can accept an argument of *any* type except for "void".
pass(source) =>
    source

plotSeries  = pass(bar_index)                         // "series int"
lineWidth   = pass(3)                                 // "const int"
plotTitle   = pass("Test plot")                       // "const string"
plotColor   = pass(chart.fg_color)                    // "input color"
plotDisplay = pass(display.all - display.status_line) // "const plot_display"

// Create a plot using the values from the five `pass()` calls.
plot(plotSeries, plotTitle, plotColor, lineWidth, display = plotDisplay)
```

We can restrict the source parameter’s type, and thus the arguments it can accept, by including a type keyword in its declaration. For example, in the modified script below, we added the [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) keyword to the declaration to specify that the parameter’s type is “int”. With this change, the last three pass() calls now cause a compilation error, because the parameter no longer allows “string”, “color”, or “plot_display” arguments:

```
//@version=6
indicator("Declared parameter type demo")

//@function Returns the value of the `source` argument.
//          The argument in each call must be an integer. No other type is allowed.
pass(int source) =>
    source

// These two calls are valid, because their arguments are "int" values.
plotSeries = pass(bar_index)
lineWidth  = pass(3)

// These three calls cause an error, because the `pass()` function no longer allows non-integer arguments.
plotTitle   = pass("Test plot")
plotColor   = pass(chart.fg_color)
plotDisplay = pass(display.all - display.status_line)

// Create a plot using the values from the five `pass()` calls.
plot(plotSeries, plotTitle, plotColor, lineWidth, display = plotDisplay)
```

## Type keywords (cont. 2)

Note that:
- If a parameter declaration includes a type keyword without a qualifier keyword, such as [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) or [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple), the compiler automatically sets the qualifier to “series” or “simple”, depending on the function’s calculations. In this example, the source parameter’s type is “series int”, because the function’s logic does not require a “simple” or weaker qualifier. See the [Qualifier keywords](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) section to learn more.

In most cases, type keywords are optional in parameter declarations. However, specifying a parameter’s type is required if:
- The parameter’s default argument is an [na value](https://www.tradingview.com/pine-script-docs/language/language/type-system/#na-value).
- The parameter declaration includes a qualifier keyword.
- The function definition includes the [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) keyword. Exported functions require declared types for every parameter. See the [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) page to learn more.
- The function definition includes the [method](https://www.tradingview.com/pine-script-reference/v6/#kw_method) keyword, and the parameter is the first one listed in the header. See the [User-defined methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) section of the [Methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) page for more information.

TipEven when not required, we recommend declaring parameter types where possible. Type keywords help promote readability, and they enable the Pine Editor to provide relevant code suggestions. Additionally, parameters with declared types help prevent unintended arguments in function calls.
