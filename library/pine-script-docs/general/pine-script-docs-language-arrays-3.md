---
title: "Arrays: Declaring arrays (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Declaring arrays (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-4.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Declaring arrays (cont. 2).

## Declaring arrays (cont. 2)

The array namespace also includes legacy functions for creating arrays of specific built-in types. These functions include [array.new_int()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_int), [array.new_float()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_float), [array.new_bool()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_bool), [array.new_color()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_color), [array.new_string()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_string), [array.new_line()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_line), [array.new_linefill()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_linefill), [array.new_label()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_label), [array.new_box()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_box) and [array.new_table()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_table).

However, we recommend using the general-purpose [array.new<type>()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new%3Ctype%3E) function, because it can create an array of any supported type, including [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

The initial_value parameter of the array.new*() functions enables users to set all initial elements in the array to a specified value or reference. If a call to these functions does not include an initial_value argument, it creates an array filled with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) elements.

The following line declares an array variable named prices and assigns it the ID of an array containing two elements. Both elements in the array hold the current bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value:

## Declaring arrays (cont. 3)

```
prices = array.new<float>(2, close)
```

To create an array without initializing all elements to the same value or reference, use [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from). This function determines the array’s size and the type of elements it stores based on the arguments in the function call. All arguments supplied to the call must be of the same type.

For example, both lines of code in the following example show two ways to create a “bool” array using [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from) and declare a variable to store its ID:

```
statesArray = array.from(close > open, high != close)

array<bool> statesArray = array.from(close > open, high != close)
```
