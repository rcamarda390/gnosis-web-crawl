---
title: "User-defined functions: Qualifier keywords (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Qualifier keywords (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-11.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Qualifier keywords (cont. 2).

## Qualifier keywords (cont. 2)

The script below calls pass() using an “int” value with the “const” qualifier, then uses the returned value as the length argument in a call to [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema) and plots the result. This script compiles successfully because our pass() call returns the same qualified type as its argument (“const int”), and the length parameter of [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema) can accept a value of that type:

```
//@version=6
indicator("Qualifier inheritance demo")

//@function Returns the value of the `source` argument without modification.
//          Each written call to the function can accept an argument of *any* type except for "void".
pass(source) =>
    source

//@variable The EMA smoothing length.
//          This `pass()` call's `source` parameter automatically inherits the "const" qualifier from its argument.
//          Therefore, the returned type is "const int".
int lengthVal = pass(14)

//@variable The EMA of `close - open`.
//          This call works as expected, because the `length` parameter of `ta.ema()` can accept "int" values with
//          "simple" or weaker qualifiers.
float emaDiff = ta.ema(close - open, length = lengthVal)

// Plot the `emaDiff` series.
plot(emaDiff, "Smoothed difference", color.purple, 3)
```

If we add [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) to the source declaration, the parameter then requires an “int” value, but it does not directly inherit the same type qualifier as its argument. Instead, the compiler first checks if it can assign “series” to the parameter, then tries using “simple” if “series” does not work.

## Qualifier keywords (cont. 3)

Our pass() function does not use the source parameter in any local function calls that require a “simple int” value, so the compiler sets its qualifier to “series”. Consequently, the function’s returned type is always “series int”, even if the source argument is a “const” value. Adding this change to the previous script thus causes a compilation error, because the length parameter of [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema) cannot accept a “series” argument; only “simple” or weaker qualifiers are allowed:

```
//@version=6
indicator("Qualifier promotion demo")

//@function Returns the value of the `source` parameter. Requires an integer.
pass(int source) =>
    source

//@variable The EMA smoothing length.
//          This `pass()` call's `source` parameter **does not** inherit the "const" qualifier.
//          Its type is promoted to "series int".
int lengthVal = pass(14)

// This call causes a *compilation error*. The `length` parameter cannot accept a "series int" value.
float emaDiff = ta.ema(close - open, length = lengthVal)

// Plot the `emaDiff` series.
plot(emaDiff, "Smoothed difference", color.purple, 3)
```

We can restrict the type qualifier of our function’s source parameter by adding a qualifier keyword to its declaration. In the script version below, we prefixed the declaration with the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword. Now, the source parameter’s type is “simple int” instead of “series int”. With this change, the script does not cause an error, because the pass() function’s returned type is now compatible with the length parameter of [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema):
