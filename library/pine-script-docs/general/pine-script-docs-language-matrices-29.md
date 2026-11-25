---
title: "Matrices: Special calculations (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Special calculations (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-30.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Special calculations (cont. 5).

## Special calculations (cont. 5)

When multiplying a matrix and an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array), this function treats the operation the same as multiplying the id1 matrix by a single-column matrix, but it returns an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) with the same number of elements as the number of matrix rows. When [matrix.mult()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.mult) passes a scalar as its id2 value, the function returns a new matrix whose elements are the elements in the id1 matrix multiplied by the id2 value.

#### ​matrix.det()​

A determinant is a scalar value associated with a square matrix that describes some of its characteristics, namely its invertibility. If a matrix has an [inverse](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), its determinant is nonzero. Otherwise, the matrix is singular (non-invertible). Scripts can calculate the determinant of a matrix via [matrix.det()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.det).

Programmers can use determinants to detect similarities between matrices, identify full-rank and rank-deficient matrices, and solve systems of linear equations, among other applications.

For example, this script uses determinants to solve a system of linear equations with a matching number of unknown values using [Cramer’s rule](https://en.wikipedia.org/wiki/Cramer's_rule). The user-defined solve() function returns the reference of an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) containing solutions for each unknown value in the system, where the n-th element of the array is the determinant of the coefficient matrix with the n-th column replaced by the column of constants divided by the determinant of the original coefficients.

In this script, we've defined the matrix m that holds coefficients and constants for these three equations:

## Special calculations (cont. 6)

```

3 * x0 + 4 * x1 - 1 * x2 = 8

5 * x0 - 2 * x1 + 1 * x2 = 4

2 * x0 - 2 * x1 + 1 * x2 = 1
```

The solution to this system is (x0 = 1, x1 = 2, x2 = 3). The script calculates these values from m via m.solve() and plots them on the chart:
