---
title: "Matrices: Special calculations"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Special calculations."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-28.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Special calculations.

## Special calculations

Pine Script features several built-in functions for performing essential matrix arithmetic and linear algebra operations, including [matrix.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sum), [matrix.diff()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.diff), [matrix.mult()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.mult), [matrix.pow()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.pow), [matrix.det()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.det), [matrix.inv()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.inv), [matrix.pinv()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.pinv), [matrix.rank()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.rank), [matrix.trace()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.trace), [matrix.eigenvalues()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.eigenvalues), [matrix.eigenvectors()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.eigenvectors), and [matrix.kron()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.kron). These functions are advanced features that facilitate a variety of matrix calculations and transformations.

Below, we explain a few fundamental functions with some basic examples.

#### ​matrix.sum()​ and ​matrix.diff()​

Scripts can perform addition and subtraction of two matrices with the same shape or a matrix and a scalar value using the [matrix.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sum) and [matrix.diff()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.diff) functions. These functions use the values from the id2 matrix or scalar to add to or subtract from the elements in id1.

## Special calculations (cont. 1)

This script demonstrates a simple example of matrix addition and subtraction in Pine. It creates a 3x3 matrix, calculates its [transpose](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), then calculates the [matrix.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sum) and [matrix.diff()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.diff) results using the two matrices. This example displays the original matrix, its [transpose](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and the resulting sum and difference matrices in labels on the chart:

## Special calculations (cont. 2)

```
//@version=6
indicator("Matrix sum and diff example")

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

//@variable A 3x3 matrix.
m = matrix.new<float>()

// Add rows to `m`.
m.add_row(0, array.from(0.5, 1.0, 1.5))
m.add_row(1, array.from(2.0, 2.5, 3.0))
m.add_row(2, array.from(3.5, 4.0, 4.5))

if bar_index == last_bar_index - 1
    // Display `m`.
    m.debugLabel(note = "A")
    // Get and display the transpose of `m`.
    matrix<float> t = m.transpose()
    t.debugLabel(bar_index + 10, note = "Aᵀ")
    // Calculate the sum of the two matrices. The resulting matrix is symmetric.
    matrix.sum(m, t).debugLabel(bar_index + 20, color.green, note = "A + Aᵀ")
    // Calculate the difference between the two matrices. The resulting matrix is antisymmetric.
    matrix.diff(m, t).debugLabel(bar_index + 30, color.red, note = "A - Aᵀ")
```
