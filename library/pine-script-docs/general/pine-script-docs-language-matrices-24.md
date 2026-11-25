---
title: "Matrices: Sorting (cont. 10)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Sorting (cont. 10)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-23.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-25.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Sorting (cont. 10).

## Sorting (cont. 10)

Note that:
- The sort_field parameter accepts only values that have the “const” [qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md); it cannot accept values qualified as “input”, “simple”, or “series”. Therefore, to sort the matrix using an input-specified field, this script uses a separate [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) call for each input combination.

When sorting matrices that store IDs of a user-defined type, it’s important to understand the following limitations:
- The sort_field argument of a [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) call must refer to an “int”, “float”, or “string” field. Attempting to sort UDT matrices using fields of other types causes a compilation error.
- While the [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) function can sort the rows of a matrix using a column containing objects that have fields with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values, it cannot sort a matrix using columns that contain [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) elements. Elements that are [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) represent nonexistent IDs, meaning that there are no associated objects from which to retrieve a field value for sorting. Attempting to sort a UDT matrix using a column with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) elements causes a runtime error.

## Sorting (cont. 11)

Refer to the [Sorting arrays of user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section of the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) page for examples of errors relating to these limitations and ways to resolve them. The principles explained in those examples also apply to sorting matrices with the [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) function.

## Concatenating

Scripts can concatenate two matrices using [matrix.concat()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.concat). This function appends the rows of an id2 matrix to the end of an id1 matrix with the same number of columns.

To create a matrix with elements representing the columns of a matrix appended to another, [transpose](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) both matrices, use [matrix.concat()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.concat) on the transposed matrices, then [transpose()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.transpose) the result.

For example, this script appends the rows of the m2 matrix to the m1 matrix and appends their columns using transposed copies of the matrices. It displays the m1 and m2 matrices and the results after concatenating their rows and columns in labels using the custom debugLabel() method:
