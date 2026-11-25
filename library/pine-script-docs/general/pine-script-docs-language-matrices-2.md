---
title: "Matrices: Using ​var​ and ​varip​ keywords"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Using ​var​ and ​varip​ keywords."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-3.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Using ​var​ and ​varip​ keywords.

## Using ​var​ and ​varip​ keywords

As with other variables, users can include the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) or [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keywords to instruct a script to declare a matrix variable on only one bar instead of on every execution of the variable’s scope. A matrix variable declared with this keyword points to the same instance throughout the span of the chart unless the script explicitly assigns another matrix reference to it. This behavior allows a matrix and its elements to persist across bars.

This script declares an m variable to reference a matrix that holds a single row of two [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) elements using the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword. On every 20th bar, the script adds 1 to the first element on the first row of the m matrix. The [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call displays this element’s value on the chart. As we see from the plot, the value of the [matrix.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.get) method call persists across bars, never returning to the initial value of 0:

```
//@version=6
indicator("var matrix demo")

//@variable A 1x2 rectangular matrix declared only at `bar_index == 0`, i.e., the first bar.
var m = matrix.new<int>(1, 2, 0)

//@variable Is `true` on every 20th bar.
bool update = bar_index % 20 == 0

if update
    int currentValue = m.get(0, 0) // Get the current value of the first row and column.
    m.set(0, 0, currentValue + 1)  // Set the first row and column element value to `currentValue + 1`.

plot(m.get(0, 0), linewidth = 3) // Plot the value from the first row and column.
```

Notice

## Using ​var​ and ​varip​ keywords (cont. 1)

Matrix variables declared using [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) behave similarly to those declared using [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var), with two key differences. Firstly, the matrices that they reference can finalize updates to their elements on any available tick – not only on a bar’s closing tick. Secondly, matrices referenced by [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variables can contain only the following data:
- Values of any [fundamental type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- IDs of the [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint), or [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row) type.
- References to objects of a [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that have fields for storing only data of either of the above types or the IDs of other [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) containing only these types.
