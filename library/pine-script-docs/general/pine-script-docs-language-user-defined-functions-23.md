---
title: "User-defined functions: Function overloading (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Function overloading (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-24.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Function overloading (cont. 7).

## Function overloading (cont. 7)

```
//@version=6
indicator("Overloads calling other overloads demo")

//@function      (Overload 1) Changes the sign of a number.
//@param value   The "float" or "int" value to process.
//@returns       The negated number.
negate(float value) =>
    -value

//@function      (Overload 2) Negates a Boolean value.
//@param value   The "bool" value to process.
//@returns       `false` if the value is `true`, or `true` if the value is `false`.
negate(bool value) =>
    not value

//@function      (Overload 3) Calculates the sRGB negative (i.e., complement) of a color.
//@param value   The "color" value to process.
//@returns       The "color" value whose red, green, and blue components are opposites of the `value` color's components
//               in the sRGB color space.
negate(color value) =>
    color.rgb(255 - color.r(value), 255 - color.g(value), 255 - color.b(value), color.t(value))

//@function      (Overload 4) Changes the sign of the product of two numbers.
//@param value1  The first "float" or "int" value to process.
//@param value2  The second value to process.
//@returns       The negated product.
negate(float value1, float value2) =>
    // Using this call in the overload's body does not cause an error, because it is *non-recursive*.
    // It refers to the *first* `negate()` implementation, not the fourth.
    negate(value1 * value2)

//@variable `true` if the current `close` value is *not* greater than the value of `open`. Otherwise, `false`.
bool notUpBar = negate(close > open)
//@variable `-close * 2` if the `notUpBar` condition is `true`, or `close * 2` if the condition is `false`.
float plotSeries = notUpBar ? negate(close, 2) : negate(close, -2)
//@variable The sRGB negative of `color.green`.
color plotColor = negate(color.green)

// Plot the value of `plotSeries` and color it using `plotColor`.
plot(plotSeries, "Test plot", plotColor, style = plot.style_area)
```

## Function overloading (cont. 8)

Note that:
- If we change the fourth overload to use a negate() call with two “float” arguments, a compilation error occurs because the overload calls itself in that case. Even if Pine allowed recursive functions, using such an overload would cause an error because it creates the equivalent of an infinite loop, where a single call activates a second call, the second call activates a third one, and so on.

## Limitations

This section explains several key limitations common to all user-defined functions. These same limitations also apply to [user-defined methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md).
