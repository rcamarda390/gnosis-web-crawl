---
title: "Matrices: The number of columns in the 'id1' matrix must equal the number of rows in the matrix (or the number of elemen"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: The number of columns in the 'id1' matrix must equal the number of rows in the matrix (or the number of elemen."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-33.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-35.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: The number of columns in the 'id1' matrix must equal the number of rows in the matrix (or the number of elemen.

## The number of columns in the 'id1' matrix must equal the number of rows in the matrix (or the number of elements in the array) 'id2'.

When using [matrix.mult()](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) to multiply an id1 matrix by an id2 matrix or array, the [matrix.rows()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.rows) or [array.size()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.size) of id2 must equal the [matrix.columns()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.columns) in id1. If they don't align, the script will raise this error.

For example, this script tries to multiply two 2x3 matrices. While adding these matrices is possible, multiplying them is not:

```
//@version=6
indicator("Invalid mult dimensions demo")

//@variable A 2x3 matrix.
matrix<float> m1 = matrix.new<float>(2, 3, 1)
//@variable A 2x3 matrix.
matrix<float> m2 = matrix.new<float>(2, 3, 2)

mSum = matrix.mult(m1, m2) // Raises an error. The number of columns in `m1` and rows in `m2` aren't equal.

plot(mSum.get(0, 0))
```

## Operation not available for non-square matrices.

Some matrix operations, including [matrix.inv()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.inv), [matrix.det()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.det), [matrix.eigenvalues()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.eigenvalues), and [matrix.eigenvectors()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.eigenvectors) only work with square matrices, i.e., matrices with the same number of rows and columns. When attempting to execute such functions on non-square matrices, the script will raise an error stating the operation isn't available or that it cannot calculate the result for the matrix id. For example:

```
//@version=6
indicator("Non-square demo")

//@variable A 3x5 matrix.
matrix<float> m = matrix.new<float>(3, 5, 1)

plot(m.det()) // Raises a runtime error. You can't calculate the determinant of a 3x5 matrix.
```

[

Previous

#### Arrays](/pine-script-docs/language/arrays)[

Next

#### Maps](/pine-script-docs/language/maps)

## On this page[

- Overview](#matrices)[
- Introduction](#introduction)[
- Declaring a matrix](#declaring-a-matrix)[
- Using var and varip keywords](#using-var-and-varip-keywords)[
- Reading and writing matrix elements](#reading-and-writing-matrix-elements)[
- matrix.get() and matrix.set()](#matrixget-and-matrixset)[
- matrix.fill()](#matrixfill)[
- Rows and columns](#rows-and-columns)[
- Retrieving](#retrieving)[
- Inserting](#inserting)[
- Removing](#removing)[
- Swapping](#swapping)[
- Replacing](#replacing)[
- Looping through a matrix](#looping-through-a-matrix)[
- for](#for)[
- for...in](#forin)[
- Copying a matrix](#copying-a-matrix)[
- Shallow copies](#shallow-copies)[
- Deep copies](#deep-copies)[
- Submatrices](#submatrices)[
- Scope and history](#scope-and-history)[
- Inspecting a matrix](#inspecting-a-matrix)[
- Manipulating a matrix](#manipulating-a-matrix)[
- Reshaping](#reshaping)[
- Reversing](#reversing)[
- Transposing](#transposing)[
- Sorting](#sorting)[
- Sorting matrices of user-defined types](#sorting-matrices-of-user-defined-types)[
- Concatenating](#concatenating)[
- Matrix calculations](#matrix-calculations)[
- Element-wise calculations](#element-wise-calculations)[
- Special calculations](#special-calculations)[
- matrix.sum() and matrix.diff()](#matrixsum-and-matrixdiff)[
- matrix.mult()](#matrixmult)[
- matrix.det()](#matrixdet)[
- matrix.inv() and matrix.pinv()](#matrixinv-and-matrixpinv)[
- matrix.rank()](#matrixrank)[
- Error handling](#error-handling)[
- The row/column index (xx) is out of bounds, row/column size is (yy).](#the-rowcolumn-index-xx-is-out-of-bounds-rowcolumn-size-is-yy)[
- The array size does not match the number of rows or columns in the matrix.](#the-array-size-does-not-match-the-number-of-rows-or-columns-in-the-matrix)[
- Cannot call matrix methods when the ID of matrix is 'na'.](#cannot-call-matrix-methods-when-the-id-of-matrix-is-na)[
