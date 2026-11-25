---
title: "Arrays: Shallow copies (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Shallow copies (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-23.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Shallow copies (cont. 1).

## Shallow copies (cont. 1)

```
//@version=6
indicator("Modifying shallow copies demo")

if barstate.islastconfirmedhistory
    //@variable References an array of arbitrary "float" values.
    array<float> original = array.from(-1.0, 4.0, 3.0, 2.0)
    //@variable References a shallow copy of the `original` array.
    array<float> copy = array.copy(original)

    //#region
    // The calls in this region modify only the *copied* array. They do not affect the original array,
    // because the `copy` and `original` variables reference separate objects.
    // If we change `copy` to `original` in these calls, they affect only the original array, not the copy.

    // Add a new element to the end of the copy.
    copy.push(1.0)
    // Remove the copy's first element.
    copy.shift()
    // Assign a new value to the copy's second element.
    copy.set(1, 3.5)
    // Sort the elements of the copy in ascending order.
    array.sort(copy)
    //#endregion

    //@variable A string representation of the original array and the copied array after modification.
    string displayStr = str.format("Original:      {0}\nModified copy: {1}", str.tostring(original), str.tostring(copy))

    // Display the text from the formatted string in a label.
    label.new(
        bar_index, 0, displayStr, style = label.style_label_center, size = 36,
        textalign = text.align_left, text_font_family = font.family_monospace
    )
```

For an array of [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), all changes to the data associated with a shallow copy are completely separate from the original array, because the only way to change the data accessed by an element in either array is by replacing the element.

## Shallow copies (cont. 2)

By contrast, it is possible to modify the data associated with arrays of [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) through a shallow copy. When the [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy) function copies an array of object IDs, it does not create new copies of the objects referenced by those elements; it creates a new array whose elements store the same IDs as the original. Consequently, if the script modifies the object referenced by one of the elements in the shallow copy, it also modifies the one referenced by the corresponding element in the original array, and vice versa, because both elements refer to the same object that exists elsewhere in memory.

The following example demonstrates this behavior. The script below creates an array containing the ID of a [chart point](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) on the last historical bar, then uses the [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy) function to create a shallow copy of that array. The script uses the [-=](https://www.tradingview.com/pine-script-reference/v6/#op_-=) and [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operators to modify the index field of the chart point referenced by the original array and the price field of the one referenced by the copy. Then, it displays formatted text containing the chart coordinates retrieved through both arrays inside labels positioned at those coordinates. Both labels anchor to the same location on the chart and display the same values, because the elements in the original array and the shallow copy access the same [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point) object:
