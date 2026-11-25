---
title: "Script structure"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/script-structure
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Script structure."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-script-structure-2.md
---

# Script structure

> Source: https://www.tradingview.com/pine-script-docs/language/script-structure · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Script structure.

A Pine script follows this general structure:

```

<version>

<declaration_statement>

<code>
```

## Version

A [compiler annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) in the following form tells the compiler which of the versions of Pine Script® the script is written in:

```
//@version=6
```

- The version number is a number from 1 to 6.
- The compiler annotation is not mandatory. When omitted, version 1 is assumed. It is strongly recommended to always use the latest version of the language.
- While it is synctactically correct to place the version compiler annotation anywhere in the script, it is much more useful to readers when it appears at the top of the script.

Notable changes to the current version of Pine Script are documented in the [Release notes](by-subject/pine-script-docs/general/pine-script-docs-release-notes.md).

## Declaration statement

All Pine scripts must contain one declaration statement, which is a call to one of these functions:
- [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator)
- [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy)
- [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library)

The declaration statement:
- Identifies the type of the script, which in turn dictates which content is allowed in it, and how it can be used and executed.
- Sets key properties of the script such as its name, where it will appear when it is added to a chart, the precision and format of the values it displays, and certain values that govern its runtime behavior, such as the maximum number of drawing objects it will display on the chart. With strategies, the properties include parameters that control backtesting, such as initial capital, commission, slippage, etc.

## Declaration statement (cont. 1)

Each script type has distinct basic requirements. Scripts that do not meet these criteria cause a compilation error:
- Indicators must call at least one function that creates a script output, such as [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot), [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor), [line.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_line.new), [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info), [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert), etc.
- [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) must call at least one [order placement command](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) or other output function.
- [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) must [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) at least one user-defined [function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), or [enum](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md).
