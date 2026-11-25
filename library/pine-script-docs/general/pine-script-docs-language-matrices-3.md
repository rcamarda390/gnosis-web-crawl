---
title: "Matrices: ​matrix.get()​ and ​matrix.set()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: ​matrix.get()​ and ​matrix.set()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-4.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: ​matrix.get()​ and ​matrix.set()​.

## ​matrix.get()​ and ​matrix.set()​

To retrieve the value from a matrix at a specified row and column index, use [matrix.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.get). This function locates the specified matrix element and returns its value. Similarly, to overwrite a specific element's value, use [matrix.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.set) to assign the element at the specified row and column to a new value.

The example below defines a square matrix m with two rows and columns and an initial_value of 0 for all elements on the first bar. The script adds 1 to each element's value on different bars using [matrix.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.get) and [matrix.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.set) method calls. It updates the first row's first value once every 11 bars, the first row's second value once every seven bars, the second row's first value once every five bars, and the second row's second value once every three bars. The script plots each element's value on the chart:

```
//@version=6
indicator("Reading and writing elements demo")

//@variable A 2x2 square matrix of `float` values.
var m = matrix.new<float>(2, 2, 0.0)

switch
    bar_index % 11 == 0 => m.set(0, 0, m.get(0, 0) + 1.0) // Adds 1 to the value at row 0, column 0 every 11th bar.
    bar_index % 7  == 0 => m.set(0, 1, m.get(0, 1) + 1.0) // Adds 1 to the value at row 0, column 1 every 7th bar.
    bar_index % 5  == 0 => m.set(1, 0, m.get(1, 0) + 1.0) // Adds 1 to the value at row 1, column 0 every 5th bar.
    bar_index % 3  == 0 => m.set(1, 1, m.get(1, 1) + 1.0) // Adds 1 to the value at row 1, column 1 every 3rd bar.

plot(m.get(0, 0), "Row 0, Column 0 Value", color.red, 2)
plot(m.get(0, 1), "Row 0, Column 1 Value", color.orange, 2)
plot(m.get(1, 0), "Row 1, Column 0 Value", color.green, 2)
plot(m.get(1, 1), "Row 1, Column 1 Value", color.blue, 2)
```

## ​matrix.fill()​

To overwrite all matrix elements with a specific value, use [matrix.fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.fill). This function points all items in the entire matrix or within the from_row/column and to_row/column index range to the value specified in the call. For example, this snippet declares a 4x4 square matrix, then fills its elements with the result of a [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) call:

```
myMatrix = matrix.new<float>(4, 4)
myMatrix.fill(math.random())
```

Note when using [matrix.fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.fill) with matrices of reference types ([line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), or [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point)) or [UDTs](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), all replaced elements will point to the same object passed in the function call.
