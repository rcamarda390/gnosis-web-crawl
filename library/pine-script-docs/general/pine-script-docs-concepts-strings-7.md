---
title: "Strings: Converting values to strings"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Converting values to strings."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-8.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Converting values to strings.

## Converting values to strings

The simplest way to convert data to strings is to call the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) function. The function can represent values of several types as strings, based on predefined or custom formats. It has the following two signatures:

```

str.tostring(value) → string

str.tostring(value, format) → string
```

The function’s value parameter accepts any “int”, “float”, “bool”, or “string” value; the reference of an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) or [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) containing values of these types; or a member of an [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

For example, this line of code creates a string representing the “float” value 123.456, with default formatting. The result is usable in “string” operations and any script outputs that display dynamic text, such as labels and tables:

```
//@variable Holds the "string" value `"123.456"`.
string numString = str.tostring(123.456)
```

## Converting values to strings (cont. 1)

The [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) function’s format parameter determines the numeric format for converted “int” and “float” values, [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), and [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md). It can use one of the following format.* constants: [format.mintick](https://www.tradingview.com/pine-script-reference/v6/#const_format.mintick), [format.percent](https://www.tradingview.com/pine-script-reference/v6/#const_format.percent), or [format.volume](https://www.tradingview.com/pine-script-reference/v6/#const_format.volume). Alternatively, programmers can use strings containing # (number sign), 0 (zero), . (period), , (comma), and % (percent sign) tokens for customized formatting patterns with specific decimal precision. The default numeric format is "#.########", which rounds fractional digits to eight decimal places without trailing zeros.

The script below uses the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) function to convert numeric values, a “bool” value, arrays, and a matrix into strings and displays the results in a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) on the last bar. The [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) calls that convert numeric values and [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) contain different format arguments to demonstrate how various formatting patterns affect the results:
