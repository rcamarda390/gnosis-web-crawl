---
title: "Loops: Looping through matrices"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Looping through matrices."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-21.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Looping through matrices.

## Looping through matrices

Pine scripts can iterate over the contents of a [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) in several different ways. Unlike [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) use two indices to reference their elements because they store data in a rectangular format. The first index refers to rows, and the second refers to columns. If a programmer opts to use [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) or [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loops to iterate through [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) instead of using [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in), they must carefully define the loop boundaries or conditions to avoid [out-of-bounds](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) errors.

This code block shows a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that performs row-wise iteration, looping through each row index in a [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) and using the value in a [matrix.row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.row) call to retrieve a row [array](https://www.tradingview.com/pine-script-reference/v6/#type_array). If the [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) is empty, the loop statement uses a final loop counter value of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) to prevent iteration. Otherwise, the final counter is the last row index, which is one less than the value returned by [matrix.rows()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.rows):

```
for rowIndex = 0 to (myMatrix.rows() == 0 ? na : myMatrix.rows() - 1)
    rowArray = myMatrix.row(rowIndex)
```

## Looping through matrices (cont. 1)

Note that:
- If we replace the [matrix.rows()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.rows) and [matrix.row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.row) calls with [matrix.columns()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.columns) and [matrix.col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.col), the loop performs column-wise iteration instead.

The [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop statement is the more convenient approach to loop over and access the rows of a [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) in order, as it automatically validates the number of rows and retrieves an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of the current row’s elements on each iteration:

```
for rowArray in myMatrix
```

When a script’s calculations require access to each row from a matrix and its corresponding index, programmers can use the [second form](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop:

```
for [rowIndex, rowArray] in myMatrix
```

Note that:
- The [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop only performs row-wise iteration on [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md). To emulate column-wise iteration, programmers can use a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop on a [transposed copy](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md).
