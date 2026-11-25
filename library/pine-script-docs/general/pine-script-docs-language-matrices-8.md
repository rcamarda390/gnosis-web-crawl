---
title: "Matrices: Removing"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Removing."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-9.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Removing.

## Removing

To remove a specific row or column from a matrix, use [matrix.remove_row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.remove_row) and [matrix.remove_col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.remove_col). These functions remove the specified row/column and decrease the index values of all rows/columns after it by one.

For this example, we've added these lines of code to our “Rows and columns demo” script from the [Inserting](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) section above:

```
// Removing example

    // Remove the first row and last column from the matrix. `m` will now have 3 rows and 3 columns.
    m.remove_row(0)
    m.remove_col(3)
    debugLabel(m, bar_index + 30, color.red, note = "Removed row 0\nand column 3")
```

This code removes the first row and the last column of the m matrix using [matrix.remove_row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.remove_row) and [matrix.remove_col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.remove_col) method calls, then displays the rows in a label at bar_index + 30. As we can see, the matrix has a 3x3 shape after the script executes this block, and the index values for all existing rows are reduced by 1:

## Swapping

To swap the rows and columns of a matrix without altering its dimensions, use [matrix.swap_rows()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.swap_rows) and [matrix.swap_columns()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.swap_columns). These functions swap the positions of the elements at the row1/column1 and row2/column2 indices.

Let's add another set of code lines to the example from the [removing](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) section. The following lines swap the first and last rows of the m matrix and display the changes in a label at bar_index + 40:

```
// Swapping example

    // Swap the first and last row. `m` retains the same dimensions.
    m.swap_rows(0, 2)
    debugLabel(m, bar_index + 40, color.purple, note = "Swapped rows 0\nand 2")
```

In the new label, we see the matrix has the same number of rows as before, and the first and last rows have traded places:

## Replacing

It may be desirable in some cases to completely replace a row or column in a matrix. To do so, [insert](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) another array’s elements at the desired row/column and [remove](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) the old elements previously at that index.

In the following code, we've defined a replaceRow() method that uses the [matrix.add_row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.add_row) function to insert the new values at the row index, and the [matrix.remove_row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.remove_row) method to remove the old row that moved to the row + 1 index. This script uses the replaceRow() method to fill the rows of a 3x3 matrix with the numbers 1-9. It draws a label on the chart before and after replacing the rows using the custom debugLabel() method:
