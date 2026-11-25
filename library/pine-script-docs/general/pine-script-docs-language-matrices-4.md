---
title: "Matrices: ​matrix.fill()​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: ​matrix.fill()​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-5.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: ​matrix.fill()​ (cont. 1).

## ​matrix.fill()​ (cont. 1)

This script declares a matrix with four rows and columns of [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) references, which it fills with a new [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) reference on the first bar. On each bar, the script sets the x property of the label referenced at row 0, column 0 to [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index), and the text property of the one referenced at row 3, column 3 to the number of labels on the chart. Although the matrix can reference 16 (4x4) labels, each element refers to the same label object, resulting in only one label on the chart with coordinates and displayed text that update on each bar:

```
//@version=6
indicator("Object matrix fill demo")

//@variable A 4x4 label matrix.
var matrix<label> m = matrix.new<label>(4, 4)

// Fill `m` with a new label object on the first bar.
if bar_index == 0
    m.fill(label.new(0, 0, textcolor = color.white, size = size.huge))

//@variable The number of label objects on the chart.
int numLabels = label.all.size()

// Set the `x` of the label from the first row and column to `bar_index`.
m.get(0, 0).set_x(bar_index)
// Set the `text` of the label at the last row and column to the number of labels.
m.get(3, 3).set_text(str.format("Total labels on the chart: {0}", numLabels))
```

## Retrieving

Scripts can retrieve all the data from a specific row or column in a matrix via the [matrix.row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.row) and [matrix.col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.col) functions. These functions return the row or column contents as an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) sized according to the other dimension of the matrix. The size of a [matrix.row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.row) array equals the number of columns ([matrix.columns()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.columns)), and the size of a [matrix.col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.col) array equals the number of rows [matrix.rows()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.rows).

The script below populates a 3x2 m matrix with the values 1 - 6 on the first chart bar. It uses [matrix.row()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.row) and [matrix.col()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.col) method calls to access the first row and column arrays from the matrix and displays them on the chart in a label along with the array sizes:
