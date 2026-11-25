---
title: "Variable declarations: Type keywords (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Type keywords (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-12.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Type keywords (cont. 1).

## Type keywords (cont. 1)

Programmers can use any of the following as the type keyword in a [single-variable declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) to set the variable’s type:
- Built-in type keywords: [int](https://www.tradingview.com/pine-script-reference/v6/#type_int), [float](https://www.tradingview.com/pine-script-reference/v6/#type_float), [bool](https://www.tradingview.com/pine-script-reference/v6/#type_bool), [color](https://www.tradingview.com/pine-script-reference/v6/#type_color), [string](https://www.tradingview.com/pine-script-reference/v6/#type_string), [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint), and [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row).
- [Collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) type identifiers, which contain the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array), [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix), or [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) keyword followed by a type template (e.g., array<int>, matrix<float>, map<string, color>).
- The names of [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

## Type keywords (cont. 2)

NoteNot all built-in types have corresponding keywords. For example, there are no keywords for the [“plot” and “hline”](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) types, or for the unique value types such as “plot_style”.

Including a type keyword in a variable declaration is usually optional, because the Pine Script compiler can automatically determine a variable’s type based on its assigned value or reference. However, a variable declaration requires a type keyword if any of the following conditions apply:
- The declaration includes a [qualifier keyword](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md).
- The variable is a constant exported by a [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md).
- The variable’s initial value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) (undefined), and the statement does not cast it to a valid type using the available [type-casting](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) functions (e.g., [int()](https://www.tradingview.com/pine-script-reference/v6/#fun_int)). See the [na value](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page for more information.

TipEven when type keywords are not required, we recommend using them in variable declarations when possible. Type keywords help promote readability, and they help the Pine Editor provide type-specific code suggestions.

If a variable declaration does not include a type keyword, the variable automatically inherits the same type as the data that the script uses to initialize it.

For example, the script below declares a variable named myVar without using a type keyword. It initializes the variable using the result of the expression last_bar_index - bar_index, which returns an “int” value. Therefore, the variable automatically inherits the “int” type:
