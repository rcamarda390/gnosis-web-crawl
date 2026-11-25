---
title: "Arrays: Slicing arrays"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Slicing arrays."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-27.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Slicing arrays.

## Slicing arrays

A slice of an array is a separate array that references the original array’s elements across a specific index range. Unlike a [copy](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), which duplicates an original array’s structure and stores the data in a different location, a slice provides direct access to a subset of the original array’s contents. Changing the elements in a slice directly changes the elements in the original array, and vice versa.

Scripts can create slices of arrays of any type by using the [array.slice()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.slice) function. The function’s index_from and index_to parameters specify the index range of the elements that the resulting slice references from the original array. The index_from parameter accepts an “int” value from 0 to one less than the array’s size. The index_to parameter requires an “int” value that is greater than the index_from value and less than or equal to the array’s size. The slice references all the original array’s elements from the index specified by the index_from argument to the index that is one less than the index_to argument.

As with the element indices in a typical array, the indices in a slice range from 0 to one less than the slice’s size. However, these indices do not directly represent the same element indices in the original array. Each element in the slice corresponds to the original array’s element at the index index_from + i, where i is the index of the slice’s element. For instance, if the index_from value is 2, the slice’s element at index 1 refers to the original array’s element at index 3.

## Slicing arrays (cont. 1)

Programmers often use slices to directly [overwrite](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [remove](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [reverse](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), or [sort](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) elements in an array over a specific index range, or to perform calculations that require only a specific subset of an array’s elements.

The following example demonstrates the unique behaviors of array slices. On the last historical bar, the script creates an array of “int” values. Then, it creates a slice of that array to reference the elements from index 1 to index 3. The script modifies the original array to change the slice’s contents, then modifies the slice to change the contents of the original array. The script displays string representations of both arrays after each change in a [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md) in the center of the chart pane:
