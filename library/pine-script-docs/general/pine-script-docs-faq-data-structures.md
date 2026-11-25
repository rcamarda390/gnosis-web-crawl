---
title: "Data structures"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-2.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures.

## What data structures can I use in Pine Script®?

Pine data structures resemble those in other programming languages, with some important differences:
-

Tuple: An arbitrary—and temporary—grouping of values of one or more types.
-

Array: An ordered sequence of values of a single type.
-

Matrix: A two-dimensional ordered sequence of values of a single type.
-

Object: An arbitrary—and persistent—collection of values of one or more types.
-

Map: An unordered sequence of key-value pairs, where the keys are of a single type and the values are of a single type.

The following sections describe each data structure in more detail.

## Tuples

A [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in Pine Script is a list of values that is returned by a [function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), or local block. Unlike in other languages, tuples in Pine serve no other function. Tuples do not have names and cannot be assigned to variables. Apart from the fact that the values are requested and returned together, the values have no relation to each other, in contrast to the other data structures described here.

To define a tuple, enclose a comma-separated list of values in square brackets.

Using a tuple to request several values from the same symbol and timeframe using a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call is more efficient than making several calls. For instance, consider a script that contains separate [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls for the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices:

```
float o = request.security(syminfo.tickerid, "D", open)
float h = request.security(syminfo.tickerid, "D", high)
float l = request.security(syminfo.tickerid, "D", low)
float c = request.security(syminfo.tickerid, "D", close)
```

Using a tuple can consolidate these calls into a single [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function call, reducing performance overhead:

```
[o, h, l, c] = request.security(syminfo.tickerid, "D", [open, high, low, close])
```

See the [Tuples](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section in the User Manual for more information.

## Arrays

[Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) store multiple values of the same [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in a single variable. Each element in an array can be efficiently accessed by its index—an integer corresponding to its position within the array.

Arrays can contain an arbitrary number of elements. Scripts can loop through arrays, testing each element in turn for certain logical conditions. There are also many built-in functions to perform different operations on arrays. This flexibility makes arrays very versatile data structures.

Arrays can be created with either the [array.new<type>()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new%3Ctype%3E) or [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from) function. In this simple example, we store the last five closing prices in an array and display it in a table:

```
//@version=6
indicator("Array example")
// Declare an array with 5 `na` values on the first bar.
var array<float> pricesArray = array.new<float>(5)
// On each bar, add a new value to the end of the array and remove the first (oldest) element.
array.push(pricesArray, close)
array.shift(pricesArray)
// Display the array and its contents in a table.
var table displayTable = table.new(position.middle_right, 1, 1)
if barstate.islast
    table.cell(displayTable, 0, 0, str.tostring(pricesArray), text_color = chart.fg_color)
```

See the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section in the User Manual for more information.
