---
title: "Matrices: Cannot call matrix methods when the ID of matrix is 'na'."
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Cannot call matrix methods when the ID of matrix is 'na'.."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-34.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Cannot call matrix methods when the ID of matrix is 'na'..

## Cannot call matrix methods when the ID of matrix is 'na'.

When a matrix variable is assigned to na, it means that the variable doesn't reference an existing object. Consequently, one cannot use built-in matrix.*() functions and methods with it. For example:

```
//@version=6
indicator("na matrix methods demo")

//@variable A `matrix` variable assigned to `na`.
matrix<float> m = na

mCopy = m.copy() // Raises a runtime error. You can't copy a matrix that doesn't exist.

if bar_index == last_bar_index - 1
    label.new(bar_index, 0, str.tostring(mCopy), color = color.navy, textcolor = color.white, size = size.huge)
```

To resolve this error, assign m to a valid matrix instance before using matrix.*() functions.

## Matrix is too large. Maximum size of the matrix is 100,000 elements.

The total number of elements in a matrix ([matrix.elements_count()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.elements_count)) cannot exceed 100,000, regardless of its shape. For example, this script will raise an error because it [inserts](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) 1000 rows with 101 elements into the m matrix:

```
//@version=6
indicator("Matrix too large demo")

var matrix<float> m = matrix.new<float>()

if bar_index == 0
    for i = 1 to 1000
        // This raises an error because the script adds 101 elements on each iteration.
        // 1000 rows * 101 elements per row = 101000 total elements. This is too large.
        m.add_row(m.rows(), array.new<float>(101, i))

plot(m.get(0, 0))
```

## The row/column index must be 0 <= from_row/column < to_row/column.

When using matrix.*() functions with from_row/column and to_row/column indices, the from_* values must be less than the corresponding to_* values, with the minimum possible value being 0. Otherwise, the script will raise a runtime error.

For example, this script shows an attempt to declare a [submatrix](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) from a 4x4 m matrix with a from_row value of 2 and a to_row value of 2, which will result in an error:

```
//@version=6
indicator("Invalid from_row, to_row demo")

//@variable A 4x4 matrix filled with a pseudorandom value.
matrix<float> m = matrix.new<float>(4, 4, math.random())

matrix<float> mSub = m.submatrix(from_row = 2, to_row = 2) // Raises an error. `from_row` can't equal `to_row`.

plot(mSub.get(0, 0))
```

## Matrices 'id1' and 'id2' must have an equal number of rows and columns to be added.

When using [matrix.sum() and matrix.diff()](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) functions, the id1 and id2 matrices must have the same number of rows and the same number of columns. Attempting to add or subtract two matrices with mismatched dimensions will raise an error, as demonstrated by this code:

```
//@version=6
indicator("Invalid sum dimensions demo")

//@variable A 2x3 matrix.
matrix<float> m1 = matrix.new<float>(2, 3, 1)
//@variable A 3x4 matrix.
matrix<float> m2 = matrix.new<float>(3, 4, 2)

mSum = matrix.sum(m1, m2) // Raises an error. `m1` and `m2` don't have matching dimensions.

plot(mSum.get(0, 0))
```
