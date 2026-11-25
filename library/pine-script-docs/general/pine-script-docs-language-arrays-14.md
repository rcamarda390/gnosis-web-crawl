---
title: "Arrays: Sorting"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Sorting."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-15.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Sorting.

## Sorting

Scripts can sort arrays containing values of the “int”, “float”, or “string” type by using the [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) function. The function’s order parameter accepts one of the two order.* constants to specify the sorting order. If the argument is [order.ascending](https://www.tradingview.com/pine-script-reference/v6/#const_order.ascending) (the default), a call to the function rearranges the specified array’s elements in ascending order by value. If the argument is [order.descending](https://www.tradingview.com/pine-script-reference/v6/#const_order.descending), the call rearranges the elements in descending order instead.

If an array contains “int” or “float” elements, the [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) function sorts the array using each element’s numeric value. If it uses ascending order, the element with the lowest value becomes the array’s first element (at index 0), and the one with the highest value becomes the last element. If it sorts in descending order, the element with the highest value becomes the first element, and the one with the lowest value becomes the last.

The following example script uses the [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from) function to create an array of arbitrary “float” values on the last historical bar. It then sorts the array in ascending order, and then in descending order, using two [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) calls. The script creates a string representation of the array after each step, then formats those representations into a single string and displays the result in a [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md):

## Sorting (cont. 1)

```
//@version=6
indicator("Sorting numeric arrays demo")

if barstate.islastconfirmedhistory
    //@variable References an array of arbitrary "float" values.
    array<float> numbers = array.from(2.1, 0.5, 1.2, 0.1, 1.4, 0.6)
    //@variable A string representing the array's unsorted, ascending, and descending order.
    string displayStr = "Unsorted:   " + str.tostring(numbers) + "\n"

    // Sort the array in ascending order.
    // The `order` argument is optional; `order.ascending` is the default.
    array.sort(numbers, order = order.ascending)
    // Concatenate a string representation of the sorted array with the `displayStr` value.
    displayStr += "Ascending:  " + str.tostring(numbers) + "\n"

    // Sort the `numbers` array again, this time in descending order.
    numbers.sort(order = order.descending)
    // Concatenate another string representation of the sorted result.
    displayStr += "Descending: " + str.tostring(numbers)

    // Display the final string's text in a label.
    label.new(
        bar_index, 0, displayStr, style = label.style_label_center, size = 30,
        textalign = text.align_left, text_font_family = font.family_monospace
    )
```

If an array contains “string” elements, the [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) function sorts the elements based on the [Unicode](https://en.wikipedia.org/wiki/Unicode) values of the strings’ individual characters. The sorting algorithm initially compares the first character in each string, then compares subsequent characters as necessary if multiple strings have matching characters at the same position. The strings that have leading characters with the lowest Unicode values move to the beginning of the array if the order is ascending, or to the end of the array if the order is descending.
