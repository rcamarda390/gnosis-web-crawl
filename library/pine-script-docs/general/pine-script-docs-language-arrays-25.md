---
title: "Arrays: Deep copies (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Deep copies (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-26.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Deep copies (cont. 2).

## Deep copies (cont. 2)

```
//@version=6
indicator("Deep copies demo")

//@function      Creates a deep copy of a reference-type array. Each element in the copy refers to a shallow copy of
//               the object referenced by the corresponding element in the original array.
//@param source  The ID of an array with elements of the `chart.point` type, a drawing type, or a user-defined type.
//@returns       The ID of the deep copy.
deepCopy(source) =>
    // Create an initial shallow copy of the `source` array.
    result = source.copy()
    // Loop through the array elements to convert the new array to a deep copy.
    for [i, item] in result
        // Copy each object referenced by `item`, and use the copy's ID as the new element at index `i`.
        copiedItem = item.copy()
        result.set(i, copiedItem)
    // Return the new array's ID.
    result

//@function Creates a string representing an array of `chart.point` IDs. Each listed item enclosed in parentheses
//          represents the `index` and `price` coordinates from the referenced chart point.
repr(array<chart.point> source) =>
    string result = "["
    for item in source
        result += str.format("(index: {0,number,#}, price: {1,number,#.#####}), ", item.index, item.price)
    result := str.substring(result, 0, str.length(result) - 2) + "]"

if barstate.islastconfirmedhistory
    //@variable References an array containing a single `chart.point` ID.
    array<chart.point> original = array.from(chart.point.from_index(index = bar_index, price = 0))
    //@variable References a deep copy of the original array. The deep copy stores a *separate* `chart.point` ID.
    array<chart.point> deepCopy = deepCopy(original)

    // These variables reference the same chart points as their respective arrays, not separate copies.
    chart.point originalPoint = original.first()
    chart.point pointFromCopy = deepCopy.first()

    // Because the deep copy of the array stores the ID of a separate chart point, these two operations no longer
    // modify the same object. The first modifies the original chart point, and the second modifies a copy.
    originalPoint.index -= 10
    pointFromCopy.price := 1

    // Create string representations of the two arrays.
    // Because both arrays now reference different objects, the two strings contain different data.
    string originalStr = "Original array:\n" + repr(original)
    string deepCopyStr = "Deep copy:\n"      + repr(deepCopy)

    // Draw labels using the chart point referenced by `originalPoint` and `pointFromCopy`.
    // The two labels now anchor to different coordinates: (x = bar_index - 10, y = 0) and (x = bar_index, y = 1).
    label.new(originalPoint, originalStr, size = 36)
    label.new(pointFromCopy, deepCopyStr, size = 36, style = label.style_label_up)
```

## Deep copies (cont. 3)

Note that:
- This script’s deepCopy() function is compatible with arrays of [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). However, it cannot copy arrays of [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) or [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) elements, because Pine Script does not include built-in *.copy() methods for those types.
