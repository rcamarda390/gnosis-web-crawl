---
title: "Loops: Looping through matrices (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Looping through matrices (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-23.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Looping through matrices (cont. 5).

## Looping through matrices (cont. 5)

The script below creates a 3x2 [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix), then accesses and modifies its elements within nested [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loops. Both loops use the [second form](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) statement to retrieve index values and corresponding items. The outer loop accesses a row index and row [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) from the [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix). The inner loop accesses each index and respective element from that [array](https://www.tradingview.com/pine-script-reference/v6/#type_array).

Within the nested loop’s iterations, the script converts each element to a “string” and initializes a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) cell at the rowIndex row and colIndex column. Then, it uses the loop header variables within [matrix.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.set) to update the [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) element. After the outer loop terminates, the script displays a “string” representation of the updated [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) within a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label):

## Looping through matrices (cont. 6)

```
//@version=6
indicator("Nested `for...in` loops on matrices demo")

if barstate.islastconfirmedhistory
    //@variable  A matrix containing numbers to display.
    matrix<float> displayNumbers = matrix.new<float>()
    // Populate the `displayNumbers` matrix and reshape to 3x2.
    displayNumbers.add_row(0, array.from(1, 2, 3, 4, 5, 6))
    displayNumbers.reshape(3, 2)

    //@variable A table that displays the elements of the `displayNumbers` before modification.
    table displayTable = table.new(
         position = position.middle_center, columns = displayNumbers.columns(), rows = displayNumbers.rows(),
         bgcolor = color.purple, border_color = color.white, border_width = 2
     )

    // Loop through the `displayNumbers`, retrieving the `rowIndex` and the current `row`.
    for [rowIndex, row] in displayNumbers
        // Loop through the current `row` on each outer loop iteration to retrieve the `colIndex` and `element`.
        for [colIndex, element] in row
            // Initialize a table cell at the `rowIndex` row and `colIndex` column displaying the current `element`.
            displayTable.cell(column = colIndex, row = rowIndex, text = str.tostring(element),
                 text_color = color.white, text_size = size.huge
             )
            // Update the `displayNumbers` value at the `rowIndex` and `colIndex`.
            displayNumbers.set(rowIndex, colIndex, math.round(math.exp(element), 3))

    // Draw a `label` to display a "string" representation of the updated `displayNumbers` matrix.
    label.new(
         x = bar_index, y = 0, text = "Matrix now modified: \n" + str.tostring(displayNumbers), color = color.orange,
         textcolor = color.white, size = size.huge, style = label.style_label_up
     )
```
