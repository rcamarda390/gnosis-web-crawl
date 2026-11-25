---
title: "Libraries: Qualified type control"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/libraries
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Libraries: Qualified type control."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-4.md
---

# Libraries

> Source: https://www.tradingview.com/pine-script-docs/concepts/libraries · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Libraries: Qualified type control.

## Qualified type control

Pine Script automatically determines the [qualified types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of the arguments in calls to library functions based on how the functions use those arguments. If a parameter is compatible with the “series” [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), its arguments automatically inherit that qualifier by default. Otherwise, Pine attempts to evaluate the argument with the “simple” qualifier. For example, consider the following exported function:

```
export myEma(int x) =>
    ta.ema(close, length = x)
```

The length parameter of the [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema) function used in our function’s scope has the expected type “simple int”. The parameter can accept “simple int”, “const int” or “input int” values, but not “series int” values. Therefore, the Pine Script compiler automatically detects that the x parameter’s qualified type is “simple int”. This behavior explains why a call such as myCustomLibrary.myEma(x = 20) compiles successfully, but a call such as myCustomLibrary.myEma(x = bar_index) causes a compilation error. A literal value of 20 is of the type “const int”, meaning the script can convert it to a “simple int” argument. In contrast, [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) has the type “series int”, and “series” arguments cannot inherit weaker qualifiers such as “simple”.

## Qualified type control (cont. 1)

While library functions cannot return “const” or “input” values, they can be written to produce “simple” results. This makes them useful in more contexts than functions returning “series” results, as some built-in functions do not allow “series” arguments. For example, [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) requires a “simple string” argument for its symbol parameter when a script does not allow [dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md). If we wrote a library function to assemble the argument to symbol in the following way, the function's result would not work with a non-dynamic request.*() call because it is of the “series string” qualified type:

```
export makeTickerid(string prefix, string ticker) =>
    prefix + ":" + ticker
```

However, by restricting the parameter qualifiers to “simple”, we can force the function to yield a “simple” result. We can achieve this by prefixing the parameters' type with the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword:

```
export makeTickerid(simple string prefix, simple string ticker) =>
    prefix + ":" + ticker
```

Note that for the function to return a “simple” value, no “series” values can be used in its calculation; otherwise the result will be a “series” value.

One can also use the [series](https://www.tradingview.com/pine-script-reference/v6/#type_series) keyword to prefix the type of a library function parameter. However, because library function parameters are qualified as “series” by default, using the keyword to specify the qualifier is often unnecessary.

## Qualified type control (cont. 2)

NoteInstances of [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) automatically inherit the “series” qualifier, regardless of how a script uses them. Therefore, libraries cannot create exported functions that rely on reference types and return “simple” values, because all calculations involving “series” data always produce “series” results. See the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn more.
