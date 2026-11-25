---
title: "Data structures: How do I create and use arrays in Pine Script?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: How do I create and use arrays in Pine Script?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-6.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: How do I create and use arrays in Pine Script?.

## How do I create and use arrays in Pine Script?

Pine Script [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) are one-dimensional collections that can hold multiple values of a single type.

Declaring arrays

Declare an array by using one of the following functions: [array.new<type>()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new%3Ctype%3E), [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from), or [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy). Arrays can be declared with the [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) keyword to have their values persist from bar to bar, or without it, so that the values initialize again on each bar. For more on the differences between declaring arrays with or without [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), see [this section](by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md) of this FAQ.

Adding and removing elements

Pine Script provides several functions for dynamically adjusting the size and contents of arrays.

Adding elements
- [array.unshift()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.unshift) inserts a new element at the beginning of an array (index 0) and increases the index values of any existing elements by one.
- [array.insert()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.insert) inserts a new element at the specified index and increases the index of existing elements at or after the insertion index by one. It accepts both positive and [negative indices](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), which reference an element’s position starting from the beginning of the array or from the end, respectively.
- [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) adds a new element at the end of an array.

## How do I create and use arrays in Pine Script? (cont. 1)

Removing elements
- [array.remove()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.remove) removes the element at the specified index and returns that element’s value. It accepts both positive and [negative indices](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), which reference an element’s position starting from the beginning of the array or from the end, respectively.
- [array.shift()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.shift) removes the first element from an array and returns its value.
- [array.pop()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.pop) removes the last element of an array and returns its value.
- [array.clear()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.clear) removes all elements from an array. Note that clearing an array won’t delete any objects that were referenced by its elements. To delete objects contained by an array, loop through the array and delete the objects first, and then clear the array.

The flexibility afforded by these functions supports various data management strategies, such as [queues](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) or [stacks](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), which are useful for custom datasets or sliding window calculations. Read more about implementing a stack or queue in [this FAQ entry](by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md).

Calculations on arrays
