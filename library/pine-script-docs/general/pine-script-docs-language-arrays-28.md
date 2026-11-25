---
title: "Arrays: Slicing arrays (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Slicing arrays (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-29.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Slicing arrays (cont. 3).

## Slicing arrays (cont. 3)

Note that:
- If the original array no longer contains elements at the indices required by the slice, the slice’s size is automatically reduced, as shown by row 3 in the table. However, the script can re-add elements to restore the slice to its maximum size, as shown by row 4.
- The maximum index range covered by a slice changes only if the script explicitly inserts new elements into the slice or removes existing ones, as shown by rows 6 and 7.
- As shown by the final table row, reassigning an array variable that a script uses to create a slice does not affect that slice. A slice always references a subset of the elements from a specific array; it is not associated with any variables or fields that store that array’s ID.

TipIf a script must access a portion of an array’s data and modify that data without affecting the contents of the original array, create a [shallow copy](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) of the slice by using the [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy) function, or use custom logic to create a [deep copy](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md). See the [Copying arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section above to learn more about copies and how they differ from slices.

## Searching arrays

We can test if a value is part of an array with the [array.includes()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.includes) function, which returns true if the element is found. We can find the first occurrence of a value in an array by using the [array.indexof()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.indexof) function. The first occurrence is the one with the lowest index. We can also find the last occurrence of a value with [array.lastindexof()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.lastindexof):

```
//@version=6
indicator("Searching in arrays")
valueInput = input.int(1)
a = array.new<float>(0)
array.push(a, 0)
array.push(a, 1)
array.push(a, 2)
array.push(a, 1)
if barstate.islast
    valueFound      = array.includes(a, valueInput)
    firstIndexFound = array.indexof(a, valueInput)
    lastIndexFound  = array.lastindexof(a, valueInput)
    label.new(bar_index, 0, "a: " + str.tostring(a) +
      "\nFirst " + str.tostring(valueInput) + (firstIndexFound != -1 ? " value was found at index: " + str.tostring(firstIndexFound) : " value was not found.") +
      "\nLast " + str.tostring(valueInput)  + (lastIndexFound  != -1 ? " value was found at index: " + str.tostring(lastIndexFound) : " value was not found."))
```
