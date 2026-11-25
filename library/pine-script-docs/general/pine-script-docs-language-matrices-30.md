---
title: "Matrices: Special calculations (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Special calculations (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-31.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Special calculations (cont. 7).

## Special calculations (cont. 7)

```
//@version=6
indicator("Determinants example", "Cramer's Rule")

//@function Solves a system of linear equations with a matching number of unknowns using Cramer's rule.
//@param    this An augmented matrix containing the coefficients for each unknown and the results of
//          the equations. For example, a row containing the values 2, -1, and 3 represents the equation
//          `2 * x0 + (-1) * x1 = 3`, where `x0` and `x1` are the unknown values in the system.
//@returns  An array containing solutions for each variable in the system.
solve(matrix<float> this) =>
    //@variable The coefficient matrix for the system of equations.
    matrix<float> coefficients = this.submatrix(from_column = 0, to_column = this.columns() - 1)
    //@variable The array of resulting constants for each equation.
    array<float> constants = this.col(this.columns() - 1)
    //@variable An array containing solutions for each unknown in the system.
    array<float> result = array.new<float>()

    //@variable The determinant value of the coefficient matrix.
    float baseDet = coefficients.det()
    matrix<float> modified = na
    for col = 0 to coefficients.columns() - 1
        modified := coefficients.copy()
        modified.add_col(col, constants)
        modified.remove_col(col + 1)

        // Calculate the solution for the column's unknown by dividing the determinant of `modified` by the `baseDet`.
        result.push(modified.det() / baseDet)

    result

//@variable A 3x4 matrix containing coefficients and results for a system of three equations.
m = matrix.new<float>()

// Add rows for the following equations:
// Equation 1: 3 * x0 + 4 * x1 - 1 * x2 = 8
// Equation 2: 5 * x0 - 2 * x1 + 1 * x2 = 4
// Equation 3: 2 * x0 - 2 * x1 + 1 * x2 = 1
m.add_row(0, array.from(3.0, 4.0, -1.0, 8.0))
m.add_row(1, array.from(5.0, -2.0, 1.0, 4.0))
m.add_row(2, array.from(2.0, -2.0, 1.0, 1.0))

//@variable An array of solutions to the unknowns in the system of equations represented by `m`.
solutions = solve(m)

plot(solutions.get(0), "x0", color.red, 3)   // Plots 1.
plot(solutions.get(1), "x1", color.green, 3) // Plots 2.
plot(solutions.get(2), "x2", color.blue, 3)  // Plots 3.
```

## Special calculations (cont. 8)

Note that:
- Solving systems of equations is particularly useful for regression analysis, e.g., linear and polynomial regression.
- Cramer's rule works fine for small systems of equations. However, it's computationally inefficient on larger systems. Other methods, such as [Gaussian elimination](https://en.wikipedia.org/wiki/Gaussian_elimination), are often preferred for such use cases.

#### ​matrix.inv()​ and ​matrix.pinv()​

For any non-singular square matrix, there is an inverse matrix that yields the identity matrix when [multiplied](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) by the original. Inverses have use in various matrix transformations and solving systems of equations. Scripts can calculate the inverse of a matrix when one exists via the [matrix.inv()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.inv) function.

For singular (non-invertible) matrices, one can calculate a generalized inverse ([pseudoinverse](https://en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse)), regardless of whether the matrix is square or has a nonzero [determinant](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), via the [matrix.pinv()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.pinv) function. Keep in mind that unlike a true inverse, the product of a pseudoinverse and the original matrix does not necessarily equal the identity matrix unless the original matrix is invertible.

The following example forms a 2x2 m matrix from user inputs, then calls [matrix.inv()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.inv) and [matrix.pinv()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.pinv) as methods to calculate the inverse or pseudoinverse of m. The script displays [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) representing the original matrix, its inverse or pseudoinverse, and their product in labels on the chart:
