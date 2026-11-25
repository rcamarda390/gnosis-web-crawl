---
title: "Arrays: Sorting (cont. 13)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Sorting (cont. 13)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-21.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Sorting (cont. 13).

## Sorting (cont. 13)

```
//@version=6
indicator("Cannot sort `na` IDs demo")

//@variable A custom type for creating objects that store a single "float" value.
type Number
    float value

if barstate.islastconfirmedhistory
    //@variable References an array of `Number` IDs, two of which are `na`.
    array<Number> numbers = array.from(Number.new(1.2), na, Number.new(5.4), na, Number.new(3.14))

    // This call causes a runtime error. The `na` elements do not refer to valid `Number` objects, so the function
    // cannot access `value` fields for sorting.
    numbers.sort()

    //@variable A string representing the array's structure.
    string displayStr = "["
    // Concatenate a string representing the `value` field from each object referenced by the sorted array.
    for number in numbers
        displayStr += str.tostring(number.value) + ", "
    // Remove the final `", "` sequence and add a closing bracket.
    displayStr := str.substring(displayStr, 0, str.length(displayStr) - 2) + "]"
    // Display the resulting string's text in a label.
    label.new(bar_index, 0, displayStr, style = label.style_label_center, size = 40, textalign = text.align_left)
```

To prevent such errors, remove all [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) IDs from a UDT array before using the [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) or [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort_indices) function on it, or replace them with the IDs of new objects that contain [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) fields instead.

## Sorting (cont. 14)

For example, the script version below includes a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) named replaceNa(), which replaces [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) Number IDs in an array with the IDs of new objects that contain [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value fields. Using this function before sorting the array with the [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) call prevents the runtime error:

## Sorting (cont. 15)

```
//@version=6
indicator("Replacing `na` IDs for sorting demo")

//@variable A custom type for creating objects that store a single "float" value.
type Number
    float value

//@function Replaces `na` instances in a specified `Number` array with the IDs of new `Number` objects with `na` fields.
replaceNa(array<Number> arrID) =>
    if array.includes(arrID, na)
        // Loop through the array referenced by `arrID`.
        for [i, objID] in arrID
            // If the `objID` variable stores `na`, replace the element at index `i` with a new `Number` ID.
            if na(objID)
                arrID.set(i, Number.new())

if barstate.islastconfirmedhistory
    //@variable References an array of `Number` IDs, two of which are `na`.
    array<Number> numbers = array.from(Number.new(1.2), na, Number.new(5.4), na, Number.new(3.14))
    // If we call `replaceNa()` before sorting the array, no error occurs, because all elements now refer
    // to a valid `Number` object.
    replaceNa(numbers)
    numbers.sort()

    //@variable A string representing the array's structure.
    string displayStr = "["
    // Concatenate a string representing the `value` field from each object referenced by the sorted array.
    for number in numbers
        displayStr += str.tostring(number.value) + ", "
    // Remove the final `", "` sequence and add a closing bracket.
    displayStr := str.substring(displayStr, 0, str.length(displayStr) - 2) + "]"
    // Display the resulting string's text in a label.
    label.new(bar_index, 0, displayStr, style = label.style_label_center, size = 40, textalign = text.align_left)
```
