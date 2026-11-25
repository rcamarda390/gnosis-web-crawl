---
title: "Loops: ​for​ loops (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: ​for​ loops (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-11.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: ​for​ loops (cont. 5).

## ​for​ loops (cont. 5)

Note that:
- Array indexing starts from 0, but the [array.size()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.size) function counts array elements starting from 1. Therefore, we must subtract 1 from the array’s size to get the maximum index value. This way, the loop counter avoids representing an [out-of-bounds](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) index on the last loop iteration.
- The [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop statement is often the preferred way to loop through [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). However, programmers may prefer a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop for some tasks, such as looping through stepped index values, iterating over a collection’s contents in reverse or a nonlinear order, and more. See the [Looping through arrays](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) and [Looping through matrices](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) sections to learn more about the best practices for looping through these collection types.

## ​for​ loops (cont. 6)

The script below executes [ta.rsi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.rsi) and [ta.mom()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.mom) calls to calculate the RSI and momentum of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) prices over three different lengths (10, 20, and 50), then displays the results using a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) on the last chart bar. It stores “string” values for the header title within [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and the “float” values of the calculated indicators within a 2x3 [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix). The script uses a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to access the elements in the arrays and initialize the displayTable header cells. It then uses nested [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loops to iterate over the row and column indices in the taMatrix, access elements, convert their values to strings, and populate the remaining table cells:
