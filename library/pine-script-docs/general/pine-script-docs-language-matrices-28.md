---
title: "Matrices: Special calculations (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Special calculations (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-29.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Special calculations (cont. 3).

## Special calculations (cont. 3)

Note that:
- In this example, we've labeled the original matrix as “A” and the transpose as “Aᵀ”.
- Adding “A” and “Aᵀ” produces a symmetric matrix, and subtracting them produces an antisymmetric matrix. The functions [matrix.is_symmetric()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_symmetric) and [matrix.is_antisymmetric()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_antisymmetric) test a matrix for these conditions.

#### ​matrix.mult()​

Scripts can multiply two matrices via the [matrix.mult()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.mult) function. This function can also multiply a matrix by an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) or a scalar value.

In the case of multiplying two matrices, unlike addition and subtraction, matrix multiplication does not require two matrices to share the same shape. However, the number of columns in the first matrix must equal the number of rows in the second one. The resulting matrix returned by [matrix.mult()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.mult) will contain the same number of rows as the id1 matrix and the same number of columns as the id2 matrix. For instance, a 2x3 matrix multiplied by a 3x4 matrix will produce a matrix with two rows and four columns, as shown below. Each value within the resulting matrix is the [dot product](https://en.wikipedia.org/wiki/Dot_product) of the corresponding row in the id1 maxtrix and column in the id2 matrix:

## Special calculations (cont. 4)

```
//@version=6
indicator("Matrix mult example")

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

//@variable A 2x3 matrix.
a = matrix.new<float>()
//@variable A 3x4 matrix.
b = matrix.new<float>()

// Add rows to `a`.
a.add_row(0, array.from(1, 2, 3))
a.add_row(1, array.from(4, 5, 6))

// Add rows to `b`.
b.add_row(0, array.from(0.5, 1.0, 1.5, 2.0))
b.add_row(1, array.from(2.5, 3.0, 3.5, 4.0))
b.add_row(0, array.from(4.5, 5.0, 5.5, 6.0))

if bar_index == last_bar_index - 1
    //@variable The result of `a` * `b`.
    matrix<float> ab = a.mult(b)
    // Display `a`, `b`, and `ab` matrices.
    debugLabel(a, note = "A")
    debugLabel(b, bar_index + 10, note = "B")
    debugLabel(ab, bar_index + 20, color.green, note = "A * B")
```

Note that:
- In contrast to the multiplication of scalars, matrix multiplication is non-commutative, i.e., matrix.mult(a, b) does not necessarily produce the same result as matrix.mult(b, a). In the context of our example, the latter will raise a runtime error because the number of columns in b doesn't equal the number of rows in a.
