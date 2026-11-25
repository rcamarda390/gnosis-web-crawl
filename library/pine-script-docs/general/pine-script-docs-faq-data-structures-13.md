---
title: "Data structures: How can I perform operations on all elements in an array? (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: How can I perform operations on all elements in an array? (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-14.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: How can I perform operations on all elements in an array? (cont. 2).

## How can I perform operations on all elements in an array? (cont. 2)

Example: retrieving array elements and indices

In our second script, we use the two-argument variant of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to access elements and their indices in an array. This method facilitates operations that depend on element indices, such as managing parallel arrays or incorporating index values into calculations. The script pairs a boolean array with an array of positive and negative random integers. The boolean array flags whether each corresponding integer in the primary array is positive.

```
//@version=6
indicator("Example: `for...in` loop with index")
// Create an array of random integers above and below 0.
var valuesArray = array.from(4, -8, 11, 78, -16, 34, 7, 99, 0, 55)
// Create an array to track the positive state of each integer.
var isPos = array.new<bool>(10, false)

// Iterate over the valuesArray using a `for...in` loop and update each corresponding element in the bool array to true
// if the value is above 0, or false if it is below 0.
for [i, eachValue] in valuesArray
    if eachValue > 0
        array.set(isPos, i, true)

// Print both arrays in a label on the last historical bar.
if barstate.islastconfirmedhistory
    label.new(bar_index +1, high, str.tostring(valuesArray) + "\n" + str.tostring(isPos), style = label.style_label_left, textcolor = chart.fg_color)
```

## What’s the most efficient way to search an array?

The obvious way to search for an element in an array is to use a [loop](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) to check each element in turn. However, there are more efficient ways to search, which can be useful in different situations. Some of the following functions return only the index of a value. Programmers can then use [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) if the script needs the actual value.

## Checking if a value is present in an array

If all the script needs to do is to check whether a certain value is present in an array or not, use the [array.includes()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.includes) function. If the element is found, the function returns [true](https://www.tradingview.com/pine-script-reference/v6/#const_true); otherwise, it returns [false](https://www.tradingview.com/pine-script-reference/v6/#const_false). This method does not return the index of the element.

The following example script checks if the value 3 is present in the values array, and displays either “found” or “not found” in a [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md).

```
//@version=6
indicator("Example: Find whether an array element is present")
array<int> values = array.from(1, 3, 5)
int searchValue = input(3, "Value to Search For")
bool valuePresent = array.includes(values, searchValue)
if barstate.islast
    label.new(bar_index, low, valuePresent ? "Search value found" : "Search value not found", textcolor = color.white)
```
