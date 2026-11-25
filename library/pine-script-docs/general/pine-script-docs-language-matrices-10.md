---
title: "Matrices: ​for​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: ​for​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-11.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: ​for​ (cont. 1).

## ​for​ (cont. 1)

```
//@version=6
indicator("for loop demo", "Matrix to table")

//@function Displays the elements of `this` matrix in a table.
//@param    this The matrix to display.
//@param    position The position of the table on the chart.
//@param    bgColor The background color of the table.
//@param    textColor The color of the text in each cell.
//@param    note A note string to display on the bottom row of the table.
//@returns  A new `table` object with cells corresponding to each element of `this` matrix.
method toTable(
     matrix<float> this, string position = position.middle_center,
     color bgColor = color.blue, color textColor = color.white,
     string note = na
 ) =>
    //@variable The number of rows in `this` matrix.
    int rows = this.rows()
    //@variable The number of columns in `this` matrix.
    int columns = this.columns()
    //@variable A table that displays the elements of `this` matrix with an optional `note` cell.
    table result = table.new(position, columns, rows + 1, bgColor)

    // Iterate over each row index of `this` matrix.
    for row = 0 to rows - 1
        // Iterate over each column index of `this` matrix on each `row`.
        for col = 0 to columns - 1
            //@variable The element from `this` matrix at the `row` and `col` index.
            float element = this.get(row, col)
            // Initialize the corresponding `result` cell with the `element` value.
            result.cell(col, row, str.tostring(element), text_color = textColor, text_size = size.huge)

    // Initialize a merged cell on the bottom row if a `note` is provided.
    if not na(note)
        result.cell(0, rows, note, text_color = textColor, text_size = size.huge)
        result.merge_cells(0, rows, columns - 1, rows)

    result // Return the `result` table.

//@variable A 3x4 matrix of values.
var m = matrix.new<float>()

if bar_index == 0
    // Add rows to `m`.
    m.add_row(0, array.from(1, 2, 3))
    m.add_row(1, array.from(5, 6, 7))
    m.add_row(2, array.from(9, 10, 11))
    // Add a column to `m`.
    m.add_col(3, array.from(4, 8, 12))
    // Display the elements of `m` in a table.
    m.toTable()
```

## ​for...in​

When a script needs to iterate over and retrieve the rows of a matrix, using the [for…in](https://www.tradingview.com/pine-script-reference/v6/#op_for...in) structure is often preferred over the standard [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop. This structure directly references the row [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) in a matrix, making it a more convenient option for such use cases. For example, this line creates a loop that returns the reference of an array representing a row in the m matrix on each iteration:

```
for row in m
```

The following indicator calculates the moving average of OHLC data with an input length and displays the values on the chart. The custom rowWiseAvg() method loops through the rows of a matrix using a [for…in](https://www.tradingview.com/pine-script-reference/v6/#op_for...in) structure to produce an array containing the [array.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.avg) value for each row array.

On the first chart bar, the script creates a new m matrix with four rows and length columns, which it queues a new column of OHLC data into by calling [matrix.add_col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.add_col) and [matrix.remove_col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.remove_col) as methods on each subsequent bar. It uses m.rowWiseAvg() to calculate the array of row-wise averages, then it plots the value of each array element on the chart:
