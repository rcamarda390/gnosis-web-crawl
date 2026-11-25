---
title: "Matrices: Special calculations (cont. 11)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Special calculations (cont. 11)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-31.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-33.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Special calculations (cont. 11).

## Special calculations (cont. 11)

Note that:
- The highest rank value a matrix can have is the minimum of its number of rows and columns. A matrix with the maximum possible rank is known as a full-rank matrix, and any matrix without full rank is known as a rank-deficient matrix.
- The [determinants](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) of full-rank square matrices are nonzero, and such matrices have [inverses](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md). Conversely, the determinant of a rank-deficient matrix is always 0.
- For any matrix that contains nothing but the same value in each of its elements (e.g., a matrix filled with 0), the rank is always 0 since none of the vectors hold unique information. For any other matrix with distinct values, the minimum possible rank is 1.

## Error handling

In addition to usual compiler errors, which occur during a script's compilation due to improper syntax, scripts using matrices can raise specific runtime errors during their execution. When a script raises a runtime error, it displays a red exclamation point next to the script title. Users can view the error message by clicking this icon.

In this section, we discuss runtime errors that users may encounter while utilizing matrices in their scripts.

## The row/column index (xx) is out of bounds, row/column size is (yy).

This runtime error occurs when trying to access indices outside the matrix dimensions with functions including [matrix.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.get), [matrix.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.set), [matrix.fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.fill), and [matrix.submatrix()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.submatrix), as well as some of the functions relating to the [rows and columns](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) of a matrix.

For example, this code contains two lines that will produce this runtime error. The m.set() method references a row index that doesn’t exist (2). The m.submatrix() method references all column indices up to to_column - 1. A to_column value of 4 results in a runtime error because the last column index referenced (3) does not exist in m:

```
//@version=6
indicator("Out of bounds demo")

//@variable A 2x3 matrix with a max row index of 1 and max column index of 2.
matrix<float> m = matrix.new<float>(2, 3, 0.0)

m.set(row = 2, column = 0, value = 1.0)     // The `row` index is out of bounds on this line. The max value is 1.
m.submatrix(from_column = 1, to_column = 4) // The `to_column` index is invalid on this line. The max value is 3.

if bar_index == last_bar_index - 1
    label.new(bar_index, 0, str.tostring(m), color = color.navy, textcolor = color.white, size = size.huge)
```

Users can avoid this error in their scripts by ensuring their function calls do not reference indices greater than or equal to the number of rows/columns.

## The array size does not match the number of rows or columns in the matrix.

When using [matrix.add_row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.add_row) and [matrix.add_col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.add_col) functions to [insert](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) rows and columns into a non-empty matrix, the size of the inserted array must align with the matrix dimensions. The size of an inserted row must match the number of columns, and the size of an inserted column must match the number of rows. Otherwise, the script will raise this runtime error. For example:

```
//@version=6
indicator("Invalid array size demo")

// Declare an empty matrix.
m = matrix.new<float>()

m.add_col(0, array.from(1, 2))    // Add a column. Changes the shape of `m` to 2x1.
m.add_col(1, array.from(1, 2, 3)) // Raises a runtime error because `m` has 2 rows, not 3.

plot(m.col(0).get(1))
```

Note that:
- When m is empty, one can insert a row or column array of any size, as shown in the first m.add_col() line.
