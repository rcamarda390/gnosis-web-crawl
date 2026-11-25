---
title: "Matrices: Shallow copies (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Shallow copies (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-13.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Shallow copies (cont. 1).

## Shallow copies (cont. 1)

It's important to note that the elements within shallow copies of a matrix have the same values or references as the original matrix. When matrices contain references to special types ([line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), or [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point)) or [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), the elements of a shallow copy reference the same objects as the original matrix.

This script declares a myMatrix variable with a newLabel as the initial value. It then copies myMatrix to a myCopy variable by calling the built-in [matrix.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.copy) function in the dot notation form myMatrix.copy,and plots the number of labels. As we see below, there's only one [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on the chart, as the element in myCopy references the same object as the element in myMatrix. Consequently, changes to the object referenced in the copied matrix affects the object referenced in the original matrix:

## Shallow copies (cont. 2)

```
//@version=6
indicator("Shallow copy demo")

//@variable Initial value of the original matrix elements.
var label newLabel = label.new(
     bar_index, 1, "Original", color = color.blue, textcolor = color.white, size = size.huge
 )

//@variable A 1x1 matrix containing a new `label` instance.
var matrix<label> myMatrix = matrix.new<label>(1, 1, newLabel)
//@variable A shallow copy of `myMatrix`.
var matrix<label> myCopy = myMatrix.copy()

//@variable The first label from the `myCopy` matrix.
label testLabel = myCopy.get(0, 0)

// Change the `text`, `style`, and `x` values of `testLabel`. Also affects the `newLabel`.
testLabel.set_text("Copy")
testLabel.set_style(label.style_label_up)
testLabel.set_x(bar_index)

// Plot the total number of labels.
plot(label.all.size(), linewidth = 3)
```

## Deep copies

One can produce a deep copy of a matrix (i.e., a matrix whose elements refer to copies of the objects referenced by the original matrix) by explicitly copying each element in the matrix.

Here, we've added a deepCopy() user-defined method to our previous script. The method creates a new matrix and uses nested [for loops](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) to assign all elements to copies of the originals. When the script calls this method instead of [matrix.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.copy), we see that there are now two labels on the chart, and any changes to the label referenced by the copied matrix do not affect the one referenced by the original matrix:
