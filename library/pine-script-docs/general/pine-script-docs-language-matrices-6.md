---
title: "Matrices: Retrieving (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Retrieving (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-7.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Retrieving (cont. 3).

## Retrieving (cont. 3)

Although changes to an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) constructed from [matrix.row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.row) or [matrix.col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.col) do not directly affect a parent matrix, it's important to note the resulting array from a matrix containing [UDTs](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or special types, including [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), or [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), behaves as a shallow copy of a row/column, i.e., the elements within an array returned from these functions reference the same objects as the corresponding matrix elements.

This script contains a custom myUDT type containing a value field with an initial value of 0. It declares a 1x1 m matrix to hold a single myUDT instance on the first bar, then calls m.row(0) to copy the first row of the matrix as an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array). On every chart bar, the script adds 1 to the value field of the first row array element. In this case, the value field of the matrix element increases on every bar as well, because both elements refer to the same object:

## Retrieving (cont. 4)

```
//@version=6
indicator("Row with reference types demo")

//@type A custom type that holds a float value.
type myUDT
    float value = 0.0

//@variable A 1x1 matrix of `myUDT` type.
var matrix<myUDT> m = matrix.new<myUDT>(1, 1, myUDT.new())
//@variable A shallow copy of the first row of `m`.
array<myUDT> row = m.row(0)
//@variable The first element of the `row`.
myUDT firstElement = row.get(0)

firstElement.value += 1.0 // Add 1 to the `value` field of `firstElement`. Also affects the element in the matrix.

plot(m.get(0, 0).value, linewidth = 3) // Plot the `value` of the `myUDT` object from the first row and column of `m`.
```

## Inserting

Scripts can add new rows and columns to a matrix via [matrix.add_row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.add_row) and [matrix.add_col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.add_col). These functions insert the values or references from an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) into a matrix at the specified row/column index. If the id matrix is empty (has no rows or columns), the array referenced by array_id in the call can be of any size. If a row/column exists at the specified index, the matrix increases the index value for the existing row/column and all after it by one.

The script below declares an empty m matrix and inserts rows and columns by calling [matrix.add_row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.add_row) and [matrix.add_col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.add_col) as methods. It first inserts an array with three elements at row 0, turning m into a 1x3 matrix, then another at row 1, changing the shape to 2x3. After that, the script inserts another array at row 0, which changes the shape of m to 3x3 and shifts the index of all rows previously at index 0 and higher. It inserts another array at the last column index, changing the shape to 3x4. Finally, it adds an array with four values at the end row index.

The resulting matrix has four rows and columns and contains values 1-16 in ascending order. The script displays the rows of the matrix after each row/column insertion with a user-defined debugLabel() function to visualize the process:
