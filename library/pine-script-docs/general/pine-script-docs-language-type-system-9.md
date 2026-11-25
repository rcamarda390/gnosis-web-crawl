---
title: "Type system: series (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: series (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-10.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: series (cont. 3).

## series (cont. 3)

For example, the script below declares a lengthInput variable with the [series](https://www.tradingview.com/pine-script-reference/v6/#type_series) keyword. Then, it attempts to use the variable as the length argument of a [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema) function call, causing a compilation error. Although the variable’s value comes from an [integer input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md), the [series](https://www.tradingview.com/pine-script-reference/v6/#type_series) keyword causes its type to become “series int” instead of “input int”. This type is not compatible with the [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.ema) function’s length parameter, because the strongest qualified type that the parameter accepts is “simple int”:

```
//@version=6
indicator("`series` keyword demo", overlay = true)

//@variable Holds a value intended for use as the `length` argument in `ta.ema()`.
//          Although the variable's value is from an input, its type is "series int" because the declaration uses the
//          `series` keyword.
series int lengthInput = input.int(20, "Length")

// This function call causes an error. The `length` parameter requires a "simple int", "input int", or "const int"
// argument; it cannot accept a "series int" value.
ema = ta.ema(close, length = lengthInput)

plot(ema)
```

## Types

Types define the categories of values in a script and determine the kinds of functions and operations with which those values are compatible. Each type represents a different kind of data. The primary types available in Pine Script consist of the following:
- Fundamental types: [int](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [float](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [bool](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [color](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and [string](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)
- [Enum types (enums)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)
- Special types: [plot](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [hline](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [line](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [linefill](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [box](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [polyline](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [label](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [table](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [chart.point](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [footprint](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [volume_row](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [array](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [matrix](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and [map](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)
- [User-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)
- [void](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)
