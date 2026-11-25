---
title: "Data structures: Matrices"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: Matrices."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-3.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: Matrices.

## Matrices

A [matrix](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) is a two-dimensional array, made of rows and columns, like a spreadsheet. Matrices, like arrays, store values of the same built-in or user-defined [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

Matrices have many built-in functions available to organize and manipulate their data. Matrices are useful for modeling complex systems, solving mathematical problems, and improving algorithm performance.

This script demonstrates a simple example of matrix addition. It creates a 3x3 matrix, calculates its [transpose](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), then calculates the [matrix.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sum) of the two matrices. This example displays [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) representing the original matrix, its transpose, and the resulting sum matrix in a [table](https://www.tradingview.com/pine-script-docs/concepts/tables/) on the chart:

## Matrices (cont. 1)

```
//@version=6
indicator("Matrix sum example")

//@variable An empty matrix of type "float".
m = matrix.new<float>()

// Add rows to the matrix containing data.
m.add_row(0, array.from(1, 2, 3))
m.add_row(1, array.from(0, 4, 2))
m.add_row(2, array.from(3, 1, 2))

var table displayTable = table.new(position.middle_right, 5, 2)
if barstate.islast
    matrix<float> t = m.transpose()
    table.cell(displayTable, 0, 0, "A",                            text_color = chart.fg_color)
    table.cell(displayTable, 0, 1, str.tostring(m),                text_color = chart.fg_color)
    table.cell(displayTable, 1, 1, "+",                            text_color = chart.fg_color)
    table.cell(displayTable, 2, 0, "Aᵀ",                           text_color = chart.fg_color)
    table.cell(displayTable, 2, 1, str.tostring(t),                text_color = chart.fg_color)
    table.cell(displayTable, 3, 1, "=",                            text_color = chart.fg_color)
    table.cell(displayTable, 4, 0, "A + Aᵀ",                       text_color = color.green)
    table.cell(displayTable, 4, 1, str.tostring(matrix.sum(m, t)), text_color = color.green)
```

See the [Matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) section in the User Manual for more information.

## Objects

Pine Script [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) are containers that group together multiple fields into one logical unit.

Objects are instances of [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) (UDTs). UDTs are similar to structs in traditional programming languages. They define the rules for what an object can contain. Scripts first create a UDT by using the [type](https://www.tradingview.com/pine-script-reference/v6/#kw_type) keyword and then create one or more objects of that type by using the UDT’s built-in new() method.

UDTs are composite types; they contain an arbitrary number of fields that can be of any type. A UDT’s field type can even be another UDT, which means that objects can contain other objects.

Our example script creates a new pivot object each time a new pivot is found, and draws a label using each of the object’s fields:

```
//@version=6
indicator("Object example", overlay = true)

// Create the pivot type with 3 fields: the x coordinate, the y coordinate, and a formatted time string.
type pivot
    int x
    float y
    string pivotTime
// Check for new pivots. `ta.pivotHigh` returns the price of the pivot.
float pivFound = ta.pivothigh(10, 10)
// When a pivot is found, create a new pivot object and generate a label using the values from its fields.
if not na(pivFound)
    pivot pivotObject = pivot.new(bar_index - 10, pivFound, str.format_time(time[10], "yyyy-MM-dd HH:mm"))
    label.new(pivotObject.x, pivotObject.y, pivotObject.pivotTime, textcolor = chart.fg_color)
```

See the User Manual page on [Objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) to learn more about working with UDTs.
