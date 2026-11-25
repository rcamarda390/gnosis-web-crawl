---
title: "Type system: const (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: const (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-4.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: const (cont. 1).

## const (cont. 1)

```
//@version=6

// All of the following global variables automatically inherit the "const" qualifier,
// because their "string" values are constants that are available at *compile time*.

//@variable The indicator's title.
INDICATOR_TITLE = "const demo"
//@variable The title of the first plot.
var PLOT1_TITLE = "High"
//@variable The title of the second plot.
PLOT2_TITLE = "Low"
//@variable The title of the third plot.
PLOT3_TITLE = "Midpoint between " + PLOT1_TITLE + " and " + PLOT2_TITLE

// Set the title of the indicator using `INDICATOR_TITLE`.
indicator(title = INDICATOR_TITLE, overlay = true)

// Set the title of each plot using the `PLOT*_TITLE` variables.
plot(high, PLOT1_TITLE)
plot(low, PLOT2_TITLE)
plot(hl2, PLOT3_TITLE)
```

Note that:
- All the variables above the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) call in this script have the “const” qualifier, because they hold a literal value or the result of [operations](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) that use only “const” values.
- All our “const” variables in this example have names in uppercase snake case so that they are easy to distinguish in the code, as recommended by our [Style guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md).
- Although the “const” variables in this script hold constant values, the script initializes them on every bar. The only exception is PLOT1_TITLE, which the script initializes only on the first bar, because its declaration includes the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword. See the [Declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section of the [Variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) page to learn more.

## const (cont. 2)

Any variable or function parameter that requires a “const” value cannot accept a value with the “input”, “simple”, or “series” qualifier, because “const” is the lowest qualifier in the [qualifier hierarchy](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

For example, the following script combines a literal string with the value of [syminfo.ticker](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.ticker) to set the value of a scriptTitle variable. Then, it attempts to use the variable as the title argument of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement, causing a compilation error. The title parameter requires a “const string” argument, but scriptTitle holds a value of the type “simple string”:

```
//@version=6

//@variable Holds a value intended for use as the `title` argument in the `indicator()` call.
//          However, this variable's type is "simple string", not "const string", because
//          the value of `syminfo.ticker` is not available until *after* compilation.
var scriptTitle = "My indicator for " + syminfo.ticker

// This statement causes an error. The `indicator()` statement cannot use a "simple string"
// value as its `title` argument. It requires a "const string" value.
indicator(title = scriptTitle)

plot(close - open)
```

Note that:
- The [syminfo.ticker](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.ticker) variable holds a “simple string” value because it depends on data that is available only at runtime. Combining this value with a literal string produces another “simple string” value, because “simple” is a stronger qualifier than “const”.
- We did not name the scriptTitle variable using snake case, because our [Style guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) recommends using lower camel case to name variables that do not hold “const” values.
