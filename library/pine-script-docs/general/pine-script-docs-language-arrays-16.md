---
title: "Arrays: Sorting (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Sorting (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-17.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Sorting (cont. 4).

## Sorting (cont. 4)

To access an array’s sorted elements without modifying the array, programmers can use the [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort_indices) function. This function creates a separate “int” array containing the indices of the original array’s elements, organized in the sorted order for those elements. Scripts can use the indices in the resulting array to [read](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) the original array’s elements in the specified order ([order.ascending](https://www.tradingview.com/pine-script-reference/v6/#const_order.ascending) by default) while also preserving the original array’s unsorted order for other calculations.

The following example script queues [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values into a persistent array across the chart. It calls the [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort_indices) function on the last historical bar to get the ID of an array containing sorted indices, and constructs a string representation of both arrays. Then, it loops through the array of indices using a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop. On each iteration, the script concatenates the string with another string representing a value from the prices array, that value’s index in the array, and the value’s sorted position. It then displays the final string in a label:

## Sorting (cont. 5)

```
//@version=6
indicator("Getting sorted indices demo")

//@variable References a persistent array that stores the last 10 `close` values.
var array<float> prices = array.new<float>(10)
// Push a new value to the end of the array, and remove the oldest (first) element.
prices.push(close)
prices.shift()

if barstate.islastconfirmedhistory
    //@variable References an "int" array containing the `prices` array indices in ascending order by element value.
    //          The `array.sort_indices()` call maps sorted positions in the array without modifying it.
    array<int> indices = prices.sort_indices()
    //@variable A formatted string to display in a label.
    string displayStr = str.format("Prices: {0}\n\nSorted indices: {1}\n\nSort results:", prices, indices)

    // Loop through the `indices` array.
    // The `i` variable stores the current index of the `indices` array's element.
    // The `index` variable stores that element's value (the index for one of the `prices` array's elements).
    // Using `index` to retrieve `prices` array's elements accesses those elements in ascending order.
    for [i, index] in indices
        // Concatenate the `displayStr` value with a string representing the sorted `prices` array element,
        // the original position (index) of the element, and the sorted position of that element.
        displayStr += str.format(
            "\nPrice: {0,number,0.000}, Original position: {1} -> Sorted position: {2}",
            prices.get(index), index, i
        )
    // Display the final string's text in a label.
    label.new(
        bar_index, 0, displayStr, style = label.style_label_center, size = 20,
        textalign = text.align_left, text_font_family = font.family_monospace
    )
```
