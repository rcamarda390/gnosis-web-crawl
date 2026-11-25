---
title: "Release notes: April 2022 (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: April 2022 (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-34.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: April 2022 (cont. 5).

## April 2022 (cont. 5)

- [matrix.is_diagonal()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.is_diagonal) - Determines if the matrix is diagonal (all elements outside the main diagonal are zero).
- [matrix.is_antidiagonal()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.is_antidiagonal) - Determines if the matrix is anti-diagonal (all elements outside the secondary diagonal are zero).
- [matrix.is_triangular()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.is_triangular) - Determines if the matrix is triangular (if all elements above or below the main diagonal are zero).
- [matrix.is_stochastic()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.is_stochastic) - Determines if the matrix is stochastic.
- [matrix.is_square()](https://www.tradingview.com/pine-script-reference/v5/#fun_matrix.is_square) - Determines if the matrix is square (it has the same number of rows and columns).

Added a new parameter for the [strategy()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy) function:
- risk_free_rate - The risk-free rate of return is the annual percentage change in the value of an investment with minimal or zero risk, used to calculate the Sharpe and Sortino ratios.

## March 2022

New array functions were added:
- [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.sort_indices) - returns an array of indices which, when used to index the original array, will access its elements in their sorted order.
- [array.percentrank()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.percentrank) - returns the percentile rank of a value in the array.
- [array.percentile_nearest_rank()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.percentile_nearest_rank) - returns the value for which the specified percentage of array values (percentile) are less than or equal to it, using the nearest-rank method.
- [array.percentile_linear_interpolation()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.percentile_linear_interpolation) - returns the value for which the specified percentage of array values (percentile) are less than or equal to it, using linear interpolation.
- [array.abs()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.abs) - returns an array containing the absolute value of each element in the original array.
- [array.binary_search()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.binary_search) - returns the index of the value, or -1 if the value is not found.
- [array.binary_search_leftmost()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.binary_search_leftmost) - returns the index of the value if it is found or the index of the next smallest element to the left of where the value would lie if it was in the array.
- [array.binary_search_rightmost()](https://www.tradingview.com/pine-script-reference/v5/#fun_array.binary_search_rightmost) - returns the index of the value if it is found or the index of the element to the right of where the value would lie if it was in the array.
