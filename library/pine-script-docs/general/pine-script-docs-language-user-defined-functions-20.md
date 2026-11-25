---
title: "User-defined functions: Function overloading (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Function overloading (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-21.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Function overloading (cont. 1).

## Function overloading (cont. 1)

```
//@function     (Overload 1) Changes the sign of a number.
//@param value  The "float" or "int" value to process.
//@returns      The negated number.
negate(float value) =>
    -value

//@function     (Overload 2) Negates a Boolean value.
//@param value  The "bool" value to process.
//@returns      `false` if the value is `true`, or `true` if the value is `false`.
negate(bool value) =>
    not value

//@function     (Overload 3) Calculates the sRGB negative (i.e., complement) of a color.
//@param value  The "color" value to process.
//@returns      The "color" value whose red, green, and blue components are opposites of the `value` color's components
//              in the sRGB color space.
negate(color value) =>
    color.rgb(255 - color.r(value), 255 - color.g(value), 255 - color.b(value), color.t(value))
```

Note that:
- The value parameter of each negate() overload automatically inherits the “series” qualifier, because its declaration includes a [type keyword](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) without a [qualifier keyword](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), and the overload does not use the parameter in a local function call that requires a “simple” or weaker qualifier.
- We included [annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) to [document](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) each separate overload. As a user writes a negate() call, the Pine Editor shows the documentation for one of the overloads in a pop-up window. While the window is open, the user can view the documentation for the other overloads by using the Up and Down arrow keys.

## Function overloading (cont. 2)

With our function overloads defined, we can use negate() calls for different type-specific tasks. The script below uses a call to each overload. First, it uses the second overload to calculate the opposite of the condition close > open. It then uses the negated condition to determine the value of a plotted series. The plotted value is the result of negate(close) if the condition is true, and the value of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) otherwise. The script colors the plot using the negative of the chart’s background color (negate(chart.bg_color)):
