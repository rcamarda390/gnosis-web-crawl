---
title: "Matrices: Sorting (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Sorting (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-20.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Sorting (cont. 1).

## Sorting (cont. 1)

```
//@version=6
indicator("Sorting numeric matrix rows demo")

//@variable The index of the column to use for sorting.
int colInput = input.int(0, "Column", 0, 2)

if barstate.islastconfirmedhistory
    //@variable References a 3x3 matrix of "int" values.
    matrix<int> numbers = matrix.new<int>()
    // Insert a row of elements into the matrix, then reshape it to 3x3.
    numbers.add_row(0, array.from(3, 2, 4, 1, 9, 6, 7, 8, 9))
    numbers.reshape(3, 3)
    // Draw a label at the current `bar_index` value to display the original structure of the matrix.
    label.new(
        bar_index, 0, "Unsorted\norder\n" + str.tostring(numbers), style = label.style_label_center, size = 36
    )

    // Sort the matrix rows in ascending order (the default) using the column at the `colInput` index.
    numbers.sort(colInput)
    // Draw a label at `bar_index + 10` to display the updated structure.
    label.new(
        bar_index + 10, 0, str.format("Ascending\n(column {0})\n{1}", colInput, str.tostring(numbers)),
        color = color.green, style = label.style_label_center, size = 36
    )

    // Sort the matrix rows in *descending* order using the column at the `colInput` index.
    numbers.sort(colInput, order.descending)
    // Draw a label at `bar_index + 20` to display the updated structure.
    label.new(
        bar_index + 20, 0, str.format("Descending\n(column {0})\n{1}", colInput, str.tostring(numbers)),
        color = color.red, style = label.style_label_center, size = 36
    )
```

## Sorting (cont. 2)

If a matrix contains “string” elements, a [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) call sorts the rows in the matrix by comparing the [Unicode](https://en.wikipedia.org/wiki/Unicode) values of individual characters in the strings from the specified column. The sorting algorithm initially compares the first character in each string, then compares subsequent characters as necessary if multiple strings have matching characters at the same position. The rows whose column elements contain leading characters with the lowest Unicode values move to the beginning of the matrix if the order is ascending, or to the end of the matrix if the order is descending.

For example, the script version below sorts a 3x3 matrix of strings in ascending and descending order using the elements from a specified column. As with the previous example, the script draws three labels to show the structure of the matrix after each step:
