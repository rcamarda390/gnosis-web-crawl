---
title: "Arrays: Shallow copies (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Shallow copies (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-24.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Shallow copies (cont. 3).

## Shallow copies (cont. 3)

```
//@version=6
indicator("Shallow copy of reference-type array demo")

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

    // The `array.copy()` call below copies the *original* chart point's *ID* into the new array.
    // It **does not** create a copy of that object for the new array to reference.

    array<chart.point> shallowCopy = array.copy(original) // Equivalent to: array.from(original.first())

    // These variables reference the same chart point as the arrays, not copies of it.
    chart.point originalPoint = original.first()
    chart.point pointFromCopy = shallowCopy.first()

    // These two operations modify the `index` and `price` fields of the **same** chart point, regardless of whether
    // they access that object using the `originalPoint` or `pointFromCopy` variable:

    originalPoint.index -= 10 // Equivalent to: pointFromCopy.index -= 10
    pointFromCopy.price := 1  // Equivalent to: originalPoint.price := 1

    // Create string representations of the two arrays.
    // Because both arrays reference the *same* object, both strings contain the *same data*.
    string originalStr    = "Original array:\n" + repr(original)
    string shallowCopyStr = "Shallow copy:\n"   + repr(shallowCopy)

    // Draw labels using the chart point referenced by `originalPoint` and `pointFromCopy`.
    // The two labels anchor to the same coordinates (x = bar_index - 10, y = 1).
    label.new(originalPoint, originalStr,    size = 36)
    label.new(pointFromCopy, shallowCopyStr, size = 36, style = label.style_label_up)
```

## Shallow copies (cont. 4)

Note that:
- Assigning the IDs retrieved from an array to separate variables does not create copies of the associated objects. For instance, the originalPoint and pointFromCopy variables in this script reference the same chart point as their respective arrays.

## Deep copies

A deep copy of a [reference-type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) array is a new array that has the same structure as the original, but stores separate elements. Unlike a [shallow copy](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), which stores the same object IDs as the original array, a deep copy contains the IDs of copies of the original objects. In other words, the deep copy references different objects initialized with the same properties as the original objects. Therefore, modifying the objects referenced by the original array or the deep copy does not affect the objects referenced by the other array.

Creating a deep copy of an array is necessary only if the array stores elements of a reference type, and the script must modify the objects referenced by the copy without modifying those referenced by the original, or vice versa. If the original and copied arrays must reference the same objects, or if the script does not modify the array’s associated objects, creating a shallow copy with the [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy) function is sufficient.

NoteFor a [value-type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) array, a shallow copy is semantically the same as a deep copy, because values are not referenced entities that the script can modify outside the array. The only way to change the data associated with the elements of a value-type array, or its copies, is to overwrite those elements.
