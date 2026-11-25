---
title: "User-defined functions: Function overloading (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Function overloading (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-22.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Function overloading (cont. 3).

## Function overloading (cont. 3)

```
//@version=6
indicator("Function overloading demo")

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

//@variable `true` if the current `close` value is *not* greater than the value of `open`. Otherwise, `false`.
bool notUpBar = negate(close > open)
//@variable The `-close` value if the `notUpBar` condition is `true`, or the `close` value if the condition is `false`.
float plotSeries = notUpBar ? negate(close) : close
//@variable The sRGB negative of the chart's background color.
color plotColor = negate(chart.bg_color)

// Plot the value of `plotSeries` and color it using `plotColor`.
plot(plotSeries, "Test plot", plotColor, style = plot.style_area)
```

It’s important to emphasize that a function overload is valid only if its signature contains a unique set of qualified types for its required parameters. Differences in optional parameters (the parameters that have default arguments) do not affect the validity of overloads. The compiler raises an error if two overloads share the same required parameter types and differ only in optional parameters, because it cannot determine which overload to use for all possible function calls.

## Function overloading (cont. 4)

For example, the following code block defines a fourth negate() overload with two “float” parameters. The overload’s first parameter requires an argument, but the second one does not because it has a default value. With this addition, any negate() call with a single “float” argument becomes ambiguous. Such a call might refer to the first overload or the fourth, and the compiler cannot confirm which one to use in that case. Therefore, the extra overload causes a compilation error:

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

// This overload is **invalid**.
// Although the function has two parameters, `scale` has a default argument. The only parameter that requires an
// argument is `value`, and that parameter shares the same type as the required parameter in Overload 1.
// Any `negate()` call with a single "float" argument is *ambiguous* in this case, so the compiler raises an error.
negate(float value, float scale = 1.0) =>
    -value * scale
```
