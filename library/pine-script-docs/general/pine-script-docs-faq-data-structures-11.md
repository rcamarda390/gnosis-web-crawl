---
title: "Data structures: How can I perform operations on all elements in an array?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: How can I perform operations on all elements in an array?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-12.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: How can I perform operations on all elements in an array?.

## How can I perform operations on all elements in an array?

In Pine Script, there are no built-in functions to apply operations across the entire array at once. Instead, scripts need to iterate through the array, performing the operation on each element one at a time.

The easiest way to retrieve each element in an array is by using a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) structure. This type of loop retrieves each element in turn, without the need for specifying the number of iterations.

The simple form of the loop has the format for element in array, where element is a variable that is assigned the current array element being accessed.

If the script’s logic requires the position of the element in the array, use the two-argument form: for [index, element] in array. This form returns both the current element and its index in a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

Example: retrieving array elements

This first example script uses an array as a [queue](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) to store [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) representing the latest four pivot highs and lows. The [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop performs two tasks:
- It adjusts the x2 endpoint of each line to the current [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index).
- It changes the colors of the lines to blue for support or orange for resistance, based on their position relative to the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price.

Note that neither of these operations requires knowing the index of the array element.
