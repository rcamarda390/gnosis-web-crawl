---
title: "Arrays: Deep copies (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Deep copies (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-25.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Deep copies (cont. 1).

## Deep copies (cont. 1)

To create a deep copy of an array, programmers can do either of the following:
- Create a new array of the same type with the [array.new<type>()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new%3Ctype%3E) function. For each element in the original array, create a copy of the referenced object, then insert the copied object’s ID into the new array at the same index.
- Create a shallow copy of the original array with the [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy) function, then convert the shallow copy to a deep copy by replacing each element with the ID of a copied object.

In the example below, we modified the second script from the [Shallow copies](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section by adding a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) named deepCopy(). The function uses an [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy) call to create an initial shallow copy of the array, then [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) through the copy’s elements to convert it to a deep copy. Each iteration creates a shallow copy of the object referenced by the current element, then calls the [array.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.set) function to replace that element with the copied object’s ID.

This version of the script calls deepCopy(original) to create a deep copy of the original array rather than creating a shallow copy. With this change, modifying the object referenced by the copied array no longer affects the one referenced by the original, because both arrays now reference different objects:
