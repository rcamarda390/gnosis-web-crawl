---
title: "Release notes: December 2021 (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: December 2021 (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-35.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-37.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: December 2021 (cont. 2).

## December 2021 (cont. 2)

Box drawings now supports text. The [box.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.new) function has five new parameters for text manipulation: text, text_size, text_color, text_valign, and text_halign. Additionally, five new functions to set the text properties of existing boxes were added:
- [box.set_text()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.set_text)
- [box.set_text_color()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.set_text_color)
- [box.set_text_size()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.set_text_size)
- [box.set_text_valign()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.set_text_valign)
- [box.set_text_halign()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.set_text_halign)

#### New built-in variables

Added new built-in variables that return the bar_index and time values of the last bar in the dataset. Their values are known at the beginning of the script's calculation:
- [last_bar_index](https://www.tradingview.com/pine-script-reference/v5/#var_last_bar_index) - Bar index of the last chart bar.
- [last_bar_time](https://www.tradingview.com/pine-script-reference/v5/#var_last_bar_time) - UNIX time of the last chart bar.

New built-in source variable:
- [hlcc4](https://www.tradingview.com/pine-script-reference/v5/#var_hlcc4) - A shortcut for (high + low + close + close)/4. It averages the high and low values with the double-weighted close.

## November 2021

#### for…in

Added a new [for…in](https://www.tradingview.com/pine-script-reference/v5/#op_for...in) operator to iterate over all elements of an array:

```
//@version=5
indicator("My Script")
int[] a1 = array.from(1, 3, 6, 3, 8, 0, -9, 5)

highest(array) =>
    var int highestNum = na
    for item in array
            if na(highestNum) or item > highestNum
        highestNum := item
    highestNum

plot(highest(a1))
```

#### Function overloads

Added function overloads. Several functions in a script can now share the same name, as long one of the following conditions is true:
- Each overload has a different number of parameters:

```
//@version=5
indicator("Function overload")

// Two parameters
mult(x1, x2) =>
    x1 * x2

// Three parameters
mult(x1, x2, x3) =>
    x1 * x2 * x3

plot(mult(7, 4))
plot(mult(7, 4, 2))
```

- When overloads have the same number of parameters, all parameters in each overload must be explicitly typified, and their type combinations must be unique:

```
//@version=5
indicator("Function overload")

// Accepts both 'int' and 'float' values - any 'int' can be automatically cast to 'float'
mult(float x1, float x2) =>
    x1 * x2

// Returns a 'bool' value instead of a number
mult(bool x1, bool x2) =>
    x1 and x2 ? true : false

mult(string x1, string x2) =>
    str.tonumber(x1) * str.tonumber(x2)

// Has three parameters, so explicit types are not required
mult(x1, x2, x3) =>
    x1 * x2 * x3

plot(mult(7, 4))
plot(mult(7.5, 4.2))
plot(mult(true, false) ? 1 : 0)
plot(mult("5", "6"))
plot(mult(7, 4, 2))
```

#### Currency conversion

## November 2021 (cont. 1)

Added a new [currency] argument to most request.*() functions. If specified, price values returned by the function will be converted from the source currency to the target currency. The following functions are affected:
- [request.dividends()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.dividends)
- [request.earnings()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.earnings)
- [request.financial()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.financial)
- [request.security()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.security)
