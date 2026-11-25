---
title: "Matrices: Scope and history (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Scope and history (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-16.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Scope and history (cont. 2).

## Scope and history (cont. 2)

Note that:
- The addData() and calcAvg() functions have no parameters, as they directly interact with the globalMatrix and length variables declared in the outer scope.
- The calcAvg() functions calculates the averages by adding previous matrices using [matrix.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sum) and multiplying all elements by 1 / length using [matrix.mult()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.mult). We discuss these and other specialized functions in the [Matrix calculations](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) section below.

## Inspecting a matrix

The ability to inspect the shape of a matrix and patterns within its elements is crucial, as it helps reveal important information about a matrix and its compatibility with various calculations and transformations. Pine Script includes several built-ins for matrix inspection, including [matrix.is_square()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_square), [matrix.is_identity()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_identity), [matrix.is_diagonal()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_diagonal), [matrix.is_antidiagonal()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_antidiagonal), [matrix.is_symmetric()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_symmetric), [matrix.is_antisymmetric()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_antisymmetric), [matrix.is_triangular()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_triangular), [matrix.is_stochastic()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_stochastic), [matrix.is_binary()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_binary), and [matrix.is_zero()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.is_zero).

To demonstrate these features, this example contains a custom inspect() method that uses conditional blocks with matrix.is_*() functions to return information about a matrix. It displays a string representation of an m matrix and the description returned from m.inspect() in labels on the chart:

## Inspecting a matrix (cont. 1)

```
//@version=6
indicator("Matrix inspection demo")

//@function Inspects a matrix using `matrix.is_*()` functions and returns a `string` describing some of its features.
method inspect(matrix<int> this)=>
    //@variable A string describing `this` matrix.
    string result = "This matrix:\n"
    if this.is_square()
        result += "- Has an equal number of rows and columns.\n"
    if this.is_binary()
        result += "- Contains only 1s and 0s.\n"
    if this.is_zero()
        result += "- Is filled with 0s.\n"
    if this.is_triangular()
        result += "- Contains only 0s above and/or below its main diagonal.\n"
    if this.is_diagonal()
        result += "- Only has nonzero values in its main diagonal.\n"
    if this.is_antidiagonal()
        result += "- Only has nonzero values in its main antidiagonal.\n"
    if this.is_symmetric()
        result += "- Equals its transpose.\n"
    if this.is_antisymmetric()
        result += "- Equals the negative of its transpose.\n"
    if this.is_identity()
        result += "- Is the identity matrix.\n"
    result

//@variable A 4x4 identity matrix.
matrix<int> m = matrix.new<int>()

// Add rows to the matrix.
m.add_row(0, array.from(1, 0, 0, 0))
m.add_row(1, array.from(0, 1, 0, 0))
m.add_row(2, array.from(0, 0, 1, 0))
m.add_row(3, array.from(0, 0, 0, 1))

if bar_index == last_bar_index - 1
    // Display the `m` matrix in a blue label.
    label.new(
         bar_index, 0, str.tostring(m), color = color.blue, style = label.style_label_right,
         textcolor = color.white, size = size.huge
     )
    // Display the result of `m.inspect()` in a purple label.
    label.new(
         bar_index, 0, m.inspect(), color = color.purple, style = label.style_label_left,
         textcolor = color.white, size = size.huge
     )
```
