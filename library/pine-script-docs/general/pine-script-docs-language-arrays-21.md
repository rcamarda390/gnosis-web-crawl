---
title: "Arrays: Sorting (cont. 16)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Sorting (cont. 16)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-22.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Sorting (cont. 16).

## Sorting (cont. 16)

Note that:
- This example moves the IDs of all objects with an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value field to the end of the array because the script’s [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) call sorts the array’s elements in ascending order. If we use [order.descending](https://www.tradingview.com/pine-script-reference/v6/#const_order.descending) as the order argument, those elements move to the beginning of the array instead.

## Reversing

Use [array.reverse()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.reverse) to reverse an array:

```
//@version=6
indicator("`array.reverse()`")
a = array.new<float>(0)
array.push(a, 0)
array.push(a, 1)
array.push(a, 2)
if barstate.islast
    array.reverse(a)
    label.new(bar_index, 0, "a: " + str.tostring(a))
```

## Copying arrays

A copy of an array is a separate [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) object initialized to have the same structure as the original. Any changes to the elements stored by the copy do not affect the contents of the original array. Scripts can create [shallow copies](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) for arrays of any type by using the [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy) function. For [reference-type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) arrays, scripts can also use custom logic to create [deep copies](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) whose elements reference separate objects.

NoteAssigning one variable’s stored array ID to another variable does not create a copy of the array. Any changes to the array referenced by one of the variables directly affect the one referenced by the other, because both refer to the same [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) object. See the [Modifying variables vs. objects](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn more about this behavior.

## Shallow copies

The [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy) function creates a shallow copy of an array of any type. A shallow copy is a new [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) object that initially has the same size as the original and stores the same values or references (IDs) as elements.

Although a shallow copy initially shares the same structure as the original array, it is an independent object. The script can [insert](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) new elements and [overwrite](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [remove](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [reverse](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), or [sort](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) existing elements in the copied array without affecting the original array’s contents, regardless of the type of elements it contains.

For example, the following script creates an array of “float” values and assigns its ID to a variable named original on the last historical bar. It then uses the [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy) function to create a shallow copy of the array and assigns its ID to a variable named copy. The script uses the [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push), [array.shift()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.shift), [array.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.set), and [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) functions to modify the copied array, then displays a string representation of the original array and the copy in a [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md). As shown by the label’s text, the copied array’s contents change, while the original array remains unchanged:
