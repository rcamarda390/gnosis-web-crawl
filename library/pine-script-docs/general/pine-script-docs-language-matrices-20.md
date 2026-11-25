---
title: "Matrices: Sorting (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Sorting (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-21.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Sorting (cont. 3).

## Sorting (cont. 3)

```
//@version=6
indicator("Sorting string matrix rows demo")

//@variable The index of the column to use for sorting.
int colInput = input.int(0, "Column", 0, 2)

if barstate.islastconfirmedhistory
    //@variable References a 3x3 matrix of "string" values.
    matrix<string> strings = matrix.new<string>()
    // Insert a row of elements into the matrix, then reshape it to 3x3.
    strings.add_row(0, array.from("A", "E", "H", "C", "D", "I", "B", "F", "G"))
    strings.reshape(3, 3)
    // Draw a label at the current `bar_index` value to display the original structure of the matrix.
    label.new(
        bar_index, 0, "Unsorted\norder\n" + str.tostring(strings), style = label.style_label_center,
        size = 36, textalign = text.align_left, text_font_family = font.family_monospace
    )

    // Sort the matrix rows in ascending order (the default) using the column at the `colInput` index.
    strings.sort(colInput)
    // Draw a label at `bar_index + 10` to display the updated structure.
    label.new(
        bar_index + 10, 0, str.format("Ascending\n(column {0})\n{1}", colInput, str.tostring(strings)),
        color = color.green, style = label.style_label_center, size = 36,
        textalign = text.align_left, text_font_family = font.family_monospace
    )

    // Sort the matrix rows in descending order using the column at the `colInput` index.
    strings.sort(colInput, order.descending)
    // Draw a label at `bar_index + 20` to display the updated structure.
    label.new(
        bar_index + 20, 0, str.format("Descending\n(column {0})\n{1}", colInput, str.tostring(strings)),
        color = color.red, style = label.style_label_center, size = 36,
        textalign = text.align_left, text_font_family = font.family_monospace
    )
```

## Sorting (cont. 4)

Note that:
- This example uses strings containing all uppercase ASCII letters. Therefore, the effect of the [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) calls is the same as sorting column strings in alphabetical order. However, if we add lowercase characters to the start of some strings, the sorting order would not be alphabetical, because all uppercase ASCII letters precede lowercase letters in the Unicode Standard. See the [Sorting](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section of the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) page for an example of this behavior.

NoteIf an “int”, “float”, or “string” matrix contains elements with [na values](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or empty strings in a column used for sorting, a [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) call moves the corresponding rows to the end of the matrix if the order argument is [order.ascending](https://www.tradingview.com/pine-script-reference/v6/#const_order.ascending), or to the beginning if the argument is [order.descending](https://www.tradingview.com/pine-script-reference/v6/#const_order.descending).
