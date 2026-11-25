---
title: "Type system: Value types (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Value types (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-14.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Value types (cont. 3).

## Value types (cont. 3)

For example, if a script uses the [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) to retrieve the value of a “bool” variable from a previous bar that does not exist, that operation returns false. Likewise, an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement with a return expression of the “bool” type returns false if none of its local blocks activate. By contrast, expressions and structures with other return types, excluding [void](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if there is no available data.

All built-in variables that represent conditions store “bool” values, including [barstate.isfirst](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isfirst), [chart.is_heikinashi](https://www.tradingview.com/pine-script-reference/v6/#var_chart.is_heikinashi), [session.ismarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ismarket), and [timeframe.isdaily](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.isdaily).

NoteIn contrast to some other languages, Pine Script does not automatically convert other types to the “bool” type in logical expressions. Scripts can explicitly convert “int” or “float” values to the “bool” type by using the [bool()](https://www.tradingview.com/pine-script-reference/v6/#fun_bool) function. See the [Type casting](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section to learn more about type conversions.

#### color

## Value types (cont. 4)

Values of the “color” type represent RGB colors, which scripts use to define the colors of chart [visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md). Color literals in Pine have the format #RRGGBB or #RRGGBBAA, where:
- Each symbol after the number sign (#) represents a [hexadecimal digit](https://en.wikipedia.org/wiki/Hexadecimal), which is a numeral from 0 to 9 or a letter from A (for 10) to F (for 15). Each set of two digits represents one of the color’s component values, ranging from 0 (00) to 255 (FF).
- The RR, GG, and BB parts represent the color’s red, green, and blue components, respectively. The last pair of digits, AA, is optional; it specifies the color’s opacity (alpha). If the pair is 00, the color is transparent. If FF or not specified, the color is fully opaque.
- All letters in the literal value can be uppercase or lowercase.

Below are several examples of literal “color” values:

```
#000000      // Black
#FF0000      // Red
#00FF00      // Green
#0000FF      // Blue
#FFFFFF      // White
#808080      // A shade of gray
#3ff7a0      // A custom green-cyan color
#FF000080    // 50% transparent red
#FF0000ff    // Equivalent to #FF0000; fully opaque red
#FF000000    // Completely transparent (invisible) red
```
