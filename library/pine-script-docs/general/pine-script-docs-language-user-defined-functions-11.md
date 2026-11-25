---
title: "User-defined functions: Qualifier keywords (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Qualifier keywords (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-12.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Qualifier keywords (cont. 4).

## Qualifier keywords (cont. 4)

```
//@version=6
indicator("Declared parameter qualifier demo")

//@function Returns the value of the `source` argument. Requires an "int" value with
//          "simple" or a weaker qualifier.
pass(simple int source) =>
    source

//@variable The EMA smoothing length.
//          This `pass()` call's result is a "simple int" value, because the function definition explicitly
//          declares that the `source` parameter's qualifier is "simple".
int lengthVal = pass(14)

// This call does not cause an error. The qualified type of `lengthVal` matches the `length` parameter's type.
float emaDiff = ta.ema(close - open, length = lengthVal)

// Plot the `emaDiff` series.
plot(emaDiff, "Smoothed difference", color.teal, 3)
```

For some types of calculations, using “series” values might not cause a compilation error, but if the values do not remain consistent across all bars, the calculations produce incorrect or unintended results. When wrapping such calculations in a function, declaring the relevant parameters with the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword – or [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) when appropriate – ensures that only unchanging arguments are allowed in each call, preventing unintended behavior.

Let’s look at an example. The following calcAvg() function calculates a moving average of a source series over length bars. The function compares the value of its avgType parameter in a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) statement to select a built-in ta.*() call to use for the average calculation:

## Qualifier keywords (cont. 5)

```
//@function Calculates a moving average of a `source` series over `length` bars.
//          The selected average calculation depends on the `avgType` value.
calcAvg(float source, int length, string avgType) =>
    switch avgType
        "ema" => ta.ema(source, length)
        "sma" => ta.sma(source, length)
        "wma" => ta.wma(source, length)
        "hma" => ta.hma(source, length)
```

The compiler raises a warning about this function’s structure inside the Pine Editor, because using calcAvg() with a dynamic avgType argument can cause unintended results. If the ta.*() call executed by the function changes on any bar, it affects the history of values used in the average calculations. See the [Time series in scopes](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section of the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page for advanced details about this behavior.

The script below executes two calcAvg() calls and plots their returned values. The first call consistently uses "ema" as its avgType argument, and the other alternates between using "ema" and "sma" as the argument. The second call’s result does not often align with the first call’s result, even on the bars where its avgType argument is "ema", because both ta.*() calls require consistent evaluation to calculate the averages for consecutive bars:
