---
title: "Matrices: Sorting (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Sorting (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-22.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Sorting (cont. 5).

## Sorting (cont. 5)

In some cases, a programmer might need to sort the columns of a matrix rather than sorting its rows. Although the [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) function does not support column-wise sorting directly, programmers can achieve this effect by sorting the [transpose](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) of the specified matrix. The steps are as follows:
1. Create a transposed copy of the matrix by calling the [matrix.transpose()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.transpose) function. The rows of the original matrix become columns in the copy, and the original columns become rows.
1. Sort the rows in the transposed matrix using a [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) function call.
1. Create a transposed copy of the sorted matrix by using a second [matrix.transpose()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.transpose) call. This step changes the sorted rows from step 2 back to columns.

The modified example below adds a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) named sortColumns() to the first example script in this section, then replaces the script’s [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) calls with calls to that function. The sortColumns() function performs the above steps to create a copy of the matrix with sorted columns. The script displays strings representing the structure of the original matrix and the sorted results in [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) on the last historical bar:

## Sorting (cont. 6)

```
//@version=6
indicator("Sorting matrix columns demo")

//@function         Creates a copy of a specified matrix with sorted columns.
//@param id         The ID of the matrix to sort.
//@param row        The index of the row to use for sorting.
//@param ascending  Optional. If `true`, the function sorts the copy in ascending order.
//                  If `false`, it sorts in descending order. The default is `true`.
//@returns          The ID of the sorted copy.
sortColumns(matrix<int> id, int row, bool ascending = true) =>
    // Create a transposed copy of the matrix. The rows in the copy correspond to the original columns.
    matrix<int> t = id.transpose()
    // Sort the rows of the transposed copy.
    t.sort(row, ascending ? order.ascending : order.descending)
    // Create a transposed copy of the sorted matrix and return its ID.
    t.transpose()

//@variable The index of the row to use for sorting.
int rowInput = input.int(0, "Row", 0, 2)

if barstate.islastconfirmedhistory
    //@variable References a 3x3 matrix of "int" values.
    matrix<int> numbers = matrix.new<int>()
    // Insert a row of elements into the matrix, then reshape it to 3x3.
    numbers.add_row(0, array.from(3, 2, 4, 1, 9, 6, 7, 8, 9))
    numbers.reshape(3, 3)
    // Draw a label at the current `bar_index` value to display the original structure of the matrix.
    label.new(
        bar_index, 0, "Unsorted\norder\n" + str.tostring(numbers), style = label.style_label_center, size = 36
    )

    // Sort the matrix columns in ascending order using the row at the `rowInput` index.
    numbers := sortColumns(numbers, rowInput, true)
    // Draw a label at `bar_index + 10` to display the updated structure.
    label.new(
        bar_index + 10, 0, str.format("Ascending\n(row {0})\n{1}", rowInput, str.tostring(numbers)),
        color = color.green, style = label.style_label_center, size = 36
    )

    // Sort the matrix columns in descending order using the row at the `rowInput` index.
    numbers := sortColumns(numbers, rowInput, false)
    // Draw a label at `bar_index + 20` to display the updated structure.
    label.new(
        bar_index + 20, 0, str.format("Descending\n(row {0})\n{1}", rowInput, str.tostring(numbers)),
        color = color.red, style = label.style_label_center, size = 36
    )
```
