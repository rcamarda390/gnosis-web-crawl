---
title: "Release notes: April 2022 (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: April 2022 (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-30.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-32.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: April 2022 (cont. 1).

## April 2022 (cont. 1)

New matrix functions were added:
- [matrix.new<type>()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.new%3Ctype%3E) - Creates a new matrix object. A matrix is a two-dimensional data structure containing rows and columns. All elements in the matrix must be of the type specified in the type template (“<type>”).
- [matrix.row()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.row) - Creates a one-dimensional array from the elements of a matrix row.
- [matrix.col()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.col) - Creates a one-dimensional array from the elements of a matrix column.
- [matrix.get()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.get) - Returns the element with the specified index of the matrix.
- [matrix.set()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.set) - Assigns value to the element at the column and row index of the matrix.
- [matrix.rows()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.rows) - Returns the number of rows in the matrix.
- [matrix.columns()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.columns) - Returns the number of columns in the matrix.
- [matrix.elements_count()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.elements_count) - Returns the total number of matrix elements.
- [matrix.add_row()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.add_row) - Adds a row to the matrix. The row can consist of na values, or an array can be used to provide values.
- [matrix.add_col()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.add_col) - Adds a column to the matrix. The column can consist of na values, or an array can be used to provide values.
- [matrix.remove_row()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.remove_row) - Removes the row of the matrix and returns an array containing the removed row's values.

## April 2022 (cont. 2)

- [matrix.remove_col()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.remove_col) - Removes the column of the matrix and returns an array containing the removed column's values.
- [matrix.swap_rows()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.swap_rows) - Swaps the rows in the matrix.
- [matrix.swap_columns()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.swap_columns) - Swaps the columns in the matrix.
- [matrix.fill()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.fill) - Fills a rectangular area of the matrix defined by the indices from_column to to_column.
- [matrix.copy()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.copy) - Creates a new matrix which is a copy of the original.
- [matrix.submatrix()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.submatrix) - Extracts a submatrix within the specified indices.
- [matrix.reverse()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.reverse) - Reverses the order of rows and columns in the matrix. The first row and first column become the last, and the last become the first.
- [matrix.reshape()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.reshape) - Rebuilds the matrix to rows x cols dimensions.
- [matrix.concat()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.concat) - Append one matrix to another.
- [matrix.sum()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.sum) - Returns a new matrix resulting from the sum of two matrices, or of a matrix and a scalar (a numerical value).
- [matrix.diff()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.diff) - Returns a new matrix resulting from the subtraction between matrices, or of matrix and a scalar (a numerical value).
