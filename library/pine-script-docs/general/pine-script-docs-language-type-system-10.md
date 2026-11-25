---
title: "Type system: Types (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Types (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-11.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Types (cont. 1).

## Types (cont. 1)

Fundamental types and enum types are also known as [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Variables of these types directly hold values. Additionally, value types can inherit any [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), depending on their use in the code. By contrast, special types and UDTs are [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Variables of these types do not store direct values; they hold references (sometimes referred to as IDs) that provide access to data stored elsewhere in memory. Instances of these types always inherit the “series” qualifier, regardless of how the script uses them.

NotePine Script also includes a set of unique value types. These types are compatible only with specific built-in parameters and operators. For example, [plot.style_line](https://www.tradingview.com/pine-script-reference/v6/#const_plot.style_line) and other plot.style_* constants are of the “plot_style” type. A value of this type is required only by the style parameter of the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function; other built-ins cannot use it. The only other way scripts can use plot.style_* constants is by assigning their values to separate variables or comparing them with the [==](https://www.tradingview.com/pine-script-reference/v6/#op_==) or [!=](https://www.tradingview.com/pine-script-reference/v6/#op_!=) operators. See the “Constants” section of the [Reference Manual](https://www.tradingview.com/pine-script-reference/v6/) to learn about other unique types and their uses.

## Types (cont. 2)

Programmers can explicitly define the type of a variable, function parameter, or field by prefixing its declaration with a type keyword (e.g., [int](https://www.tradingview.com/pine-script-reference/v6/#type_int)) or a type identifier (e.g., array<int>). Specifying types in code is usually optional, because the compiler can automatically determine type information in most cases. However, type specification is required when:
- Declaring [variables](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) parameters, or [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) fields with initial [na values](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- Defining the parameters of exported [library functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md), or declaring exported constants.
- Using [qualifier keywords](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in a variable or parameter declaration.
- Declaring the first parameter of a [user-defined method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md).

TipEven when specifying a type in the code is not mandatory, doing so helps to promote code readability. Additionally, using type keywords helps the Pine Editor provide relevant code suggestions.
