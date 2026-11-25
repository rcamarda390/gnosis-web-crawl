---
title: "Type system: Value types (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Value types (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-13.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Value types (cont. 1).

## Value types (cont. 1)

Literal floating-point values in Pine have two different formats:
- A sequence of decimal digits that contains a decimal point (.) to separate the number’s whole and fractional parts. This format can include a unary [+](https://www.tradingview.com/pine-script-reference/v6/#op_+) or [-](https://www.tradingview.com/pine-script-reference/v6/#op_-) operator at the beginning to specify the number’s sign.
- A number, with an optional decimal point, followed by e or E and an additional whole number. The number before and after e or E can include the unary [+](https://www.tradingview.com/pine-script-reference/v6/#op_+) or [-](https://www.tradingview.com/pine-script-reference/v6/#op_-) operator. This format represents a floating-point number in [E notation](https://en.wikipedia.org/wiki/Scientific_notation#E_notation). It translates to “X multiplied by 10 raised to the power of Y”, where “X” is the number before e or E, and “Y” is the number that follows. This format provides a compact way to represent very large or very small values.

Below are a few examples of floating-point literals:

```
3.14159    // Rounded value of Pi (π)
-3.0
6.02e23    // 6.02 * 10^23 (a very large number)
1.6e-19    // 1.6 * 10^-19 (a very small number)
```

The internal precision of “float” values in Pine Script is 1e-16. Floating-point values in Pine cannot precisely represent numbers with more than 16 fractional digits. However, note that [comparison operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) automatically round “float” operands to nine fractional digits.

## Value types (cont. 2)

Many built-in variables store “float” values, including [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [hlcc4](https://www.tradingview.com/pine-script-reference/v6/#var_hlcc4), [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume), [ta.vwap](https://www.tradingview.com/pine-script-reference/v6/#var_ta.vwap), and [strategy.position_size](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_size).

NotePine Script automatically converts “int” values to the “float” type if a script passes those values to variables or function parameters that require “float” values. Likewise, Pine converts “int” values to “float” in arithmetic or comparison [operations](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) that include a “float” operand. See the [Type casting](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section to learn more.

#### bool

Values of the “bool” type represent the [Boolean](https://en.wikipedia.org/wiki/Boolean_data_type) truth values of conditions (true or false). Scripts use these values in [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) and expressions to trigger specific calculations in the code. All comparison and logical [operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) return “bool” values.

There are only two possible “bool” literals in Pine Script:

```
true    // true value
false   // false value
```

In contrast to most other types, values of the “bool” type are never [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). Any expression or structure with the “bool” return type returns false instead of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if data is not available.
