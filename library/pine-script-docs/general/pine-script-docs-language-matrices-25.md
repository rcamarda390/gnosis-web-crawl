---
title: "Matrices: Concatenating (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Concatenating (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-26.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Concatenating (cont. 1).

## Concatenating (cont. 1)

```
//@version=6
indicator("Concatenation demo")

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

//@variable A 2x3 matrix filled with 1s.
matrix<int> m1 = matrix.new<int>(2, 3, 1)
//@variable A 2x3 matrix filled with 2s.
matrix<int> m2 = matrix.new<int>(2, 3, 2)

//@variable The transpose of `m1`.
t1 = m1.transpose()
//@variable The transpose of `m2`.
t2 = m2.transpose()

if bar_index == last_bar_index - 1
    // Display the original matrices.
    m1.debugLabel(note = "Matrix 1")
    m2.debugLabel(bar_index + 10, note = "Matrix 2")
    // Append the rows of `m2` to the end of `m1` and display `m1`.
    m1.concat(m2)
    m1.debugLabel(bar_index + 20, color.blue, note = "Appended rows")
    // Append the rows of `t2` to the end of `t1`, then display the transpose of `t1`.
    t1.concat(t2)
    t1.transpose().debugLabel(bar_index + 30, color.purple, note = "Appended columns")
```

## Element-wise calculations

Pine scripts can calculate the average, minimum, maximum, and mode of all elements within a matrix via [matrix.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.avg), [matrix.min()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.min), [matrix.max()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.max), and [matrix.mode()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.mode). These functions operate the same as their array.* equivalents, allowing users to run element-wise calculations on a matrix, its [submatrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and its [rows and columns](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) using the same syntax. For example, the built-in *.avg() functions called on a 3x3 matrix with values 1-9 and an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) with the same nine elements will both return a value of 5.

## Element-wise calculations (cont. 1)

The script below uses *.avg(), *.max(), and *.min() methods to calculate developing averages and extremes of OHLC data in a period. It adds a new column of [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), and [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values to the end of the ohlcData matrix whenever queueColumn is true. When false, the script uses the [matrix.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.get) and [matrix.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.set) methods to adjust the elements in the last column for developing HLC values in the current period. It uses the ohlcData matrix, a submatrix, and row and column arrays to calculate the developing OHLC4 and HL2 averages over length periods, the maximum high and minimum low over length periods, and the current period's developing OHLC4 price:
