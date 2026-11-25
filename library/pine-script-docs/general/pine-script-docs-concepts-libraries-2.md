---
title: "Libraries: Creating a library (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/libraries
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Libraries: Creating a library (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-3.md
---

# Libraries

> Source: https://www.tradingview.com/pine-script-docs/concepts/libraries · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Libraries: Creating a library (cont. 1).

## Creating a library (cont. 1)

Note that:
- The //@description, //@enum, //@type, //@field, //@function, //@param, and //@returns [compiler annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) are optional but we highly recommend you use them. These annotations document the library's code and populate the default library description, which authors can use when publishing the library.
- The [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) keyword is mandatory.
- <parameter_type> is mandatory, contrary to user-defined function parameter definitions in indicators or strategies, which are typeless.
- <script_code> can be any code one would normally use in an indicator, including [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md).

This is an example library:

```
//@version=6

// @description Provides functions calculating the all-time high/low of values.
library("AllTimeHighLow", true)

// @function Calculates the all-time high of a series.
// @param val Series to use (`high` is used if no argument is supplied).
// @returns The all-time high for the series.
export hi(float val = high) =>
    var float ath = val
    ath := math.max(ath, val)

// @function Calculates the all-time low of a series.
// @param val Series to use (`low` is used if no argument is supplied).
// @returns The all-time low for the series.
export lo(float val = low) =>
    var float atl = val
    atl := math.min(atl, val)

plot(hi())
plot(lo())
```

## Library functions

Exported functions and methods have slightly different requirements and constraints compared to non-exported functions.

In exported library function signatures (their first line):
- The [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) is mandatory.
- The function’s signature must include type keywords to specify the required [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) for each parameter.
- Programmers can include either the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) or [series](https://www.tradingview.com/pine-script-reference/v6/#type_series) qualifier keywords to specify the qualified type that each parameter accepts. See the [next section](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) for more information.

Exported library functions have the following constraints:
- They cannot use variables from the library’s global scope except for those with the “const” qualifier, meaning they cannot use global variables initialized from script inputs, for example, or globally declared [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md).
- They cannot include calls to any input.*() functions.
- They can include request.*() calls in their local scopes (if the dynamic_requests parameter is not set to false in the library declaration statement), but the expression arguments of these calls cannot depend on any exported function parameters. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page to learn more about dynamic requests.
- They can contain [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function calls, and a user can create an alert from a script that consumes such a function, but a user cannot create an alert directly from that library running on the chart.

## Library functions (cont. 1)

Library functions always return “simple” or “series” results. They do not return values with weaker [qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Consequently, scripts cannot use their returned values in locations requiring “const” or “input” values. For example, a library function cannot calculate an argument for the show_last parameter in a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call because the parameter requires an “input int” or “const int” value.
