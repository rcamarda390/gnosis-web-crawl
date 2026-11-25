---
title: "Loops: ​for...in​ loops (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: ​for...in​ loops (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-17.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: ​for...in​ loops (cont. 2).

## ​for...in​ loops (cont. 2)

NoteScripts can modify the sizes of arrays and matrices directly within a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop’s local scope. When a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop changes the size of a collection during an iteration, the loop’s header uses the updated size to control subsequent iterations, just like an equivalent [for](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loop that uses array.size(id) - 1 or matrix.rows(id) - 1 as the to_num argument.

## Looping through arrays

Pine scripts can iterate over the elements of [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) using any loop structure. However, the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop is typically the most convenient because it automatically verifies the size of an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) when controlling iterations. With other loop structures, programmers must carefully set the header’s boundaries or conditions to prevent the loop from attempting to access an element at a nonexistent index.

For example, a [for](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) loop can access an array’s elements using the counter variable as the lookup index in functions such as [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get). However, programmers must ensure the counter always represents a valid index to prevent [out-of-bounds](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) errors. Additionally, if an array might be empty, programmers must set conditions to prevent the loop’s execution entirely.

The code below shows a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop whose counter boundaries depend on the number of elements in an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array). If the array is empty, containing zero elements, the header’s final counter value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), which prevents iteration. Otherwise, the final value is one less than the array’s [size](https://www.tradingview.com/pine-script-reference/v6/#fun_array.size) (i.e., the index of the last element):

```
for index = 0 to (array.size(myArray) == 0 ? na : array.size(myArray) - 1)
    element = array.get(myArray, index)
```

## Looping through arrays (cont. 1)

In contrast, a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop automatically validates an array’s size and directly accesses its elements, providing a more convenient solution than a traditional [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop. The line below achieves the same effect as the code above without requiring the programmer to define boundaries explicitly or use the [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) function to access each element:

```
for element in myArray
```

The following example examines bars on a lower timeframe to gauge the strength of intrabar trends within each chart bar. The script uses a [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) call to retrieve an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of intrabar [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2) prices from a calculated lowerTimeframe. Then, it uses a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to access each price within the intrabarPrices array and compare the value to the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) to calculate the bar’s strength. The script plots the strength as columns in a separate pane:
