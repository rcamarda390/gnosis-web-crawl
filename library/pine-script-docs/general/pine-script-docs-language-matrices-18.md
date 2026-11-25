---
title: "Matrices: Transposing (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Transposing (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-19.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Transposing (cont. 1).

## Transposing (cont. 1)

```
//@version=6
indicator("Transpose example")

//@function Displays the rows of a matrix in a label with a note.
//@param    this The matrix to display.
//@param    barIndex The `bar_index` to display the label at.
//@param    bgColor The background color of the label.
//@param    textColor The color of the label's text.
//@param    note The text to display above the rows.
method debugLabel(
     matrix<float> this, int barIndex = bar_index, color bgColor = color.blue,
     color textColor = color.white, string note = ""
 ) =>
    labelText = note + "\n" + str.tostring(this)
    if barstate.ishistory
        label.new(
             barIndex, 0, labelText, color = bgColor, style = label.style_label_center,
             textcolor = textColor, size = size.huge
         )

//@variable A 2x4 matrix.
matrix<int> m = matrix.new<int>()

// Add columns to `m`.
m.add_col(0, array.from(1, 5))
m.add_col(1, array.from(2, 6))
m.add_col(2, array.from(3, 7))
m.add_col(3, array.from(4, 8))

//@variable The transpose of `m`. Has a 4x2 shape.
matrix<int> mt = m.transpose()

if bar_index == last_bar_index - 1
    m.debugLabel(note = "Original")
    mt.debugLabel(bar_index + 10, note = "Transpose")
```

## Sorting

Scripts can sort a matrix containing “int”, “float”, or “string” values by using the [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) function. This function rearranges the rows of a matrix in a specified order by comparing the elements in a specified column.

The column parameter specifies the index of the column to use for sorting. The default value is 0, meaning that a call to the function compares elements in the first column by default.

The order parameter accepts one of the two order.* constants. If the argument is [order.ascending](https://www.tradingview.com/pine-script-reference/v6/#const_order.ascending) (the default), a [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) call sorts the matrix rows in ascending order based on the values from the given column. If the argument is [order.descending](https://www.tradingview.com/pine-script-reference/v6/#const_order.descending), it sorts the rows in descending order instead.

If a matrix contains “int” or “float” elements, a call to the [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) function sorts the rows in the matrix by comparing a column’s numeric values. If the order is ascending, the row of the column element with the lowest value becomes the first row (at row index 0), and the row of the element with the highest value becomes the last row. The opposite applies when sorting in descending order.

For example, the following script sorts a 3x3 “int” matrix in ascending and descending order using values from a specified column. After each step, it creates a string representation of the matrix and displays the result in a separate [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md):
