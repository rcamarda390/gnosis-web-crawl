---
title: "Loops: Looping through matrices (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Looping through matrices (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-22.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Looping through matrices (cont. 2).

## Looping through matrices (cont. 2)

The following example creates a custom string representing the rows of a [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) with extra information. When the script executes on the last historical bar, it creates a 3x3 matrix populated with values from [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) calls. Using the [first form](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop, the script iterates through each row in the matrix to create a “string” value representing the row’s contents, its average, and whether the average is above 0.5. Before the end of each iteration, the script concatenates the constructed string with the labelText value. After the loop ends, the script creates a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) to display the labelText variable’s final value:

## Looping through matrices (cont. 3)

```
//@version=6
indicator("`for row in matrix` demo", "Custom matrix label")

//@variable Generates a pseudorandom value between 0 and 1, rounded to 4 decimal places.
rand() =>
    math.round(math.random(), 4)

if barstate.islastconfirmedhistory
    //@variable A matrix of randomized values to format and display in a `label`.
    matrix<float> randomMatrix = matrix.new<float>()
    // Add a row of 9 randomized values and reshape the matrix to 3x3.
    randomMatrix.add_row(
         0, array.from(rand(), rand(), rand(), rand(), rand(), rand(), rand(), rand(), rand())
     )
    randomMatrix.reshape(3, 3)

    //@variable A custom "string" representation of `randomMatrix` information. Modified within a loop.
    string labelText = "Matrix rows: \n"

    // Loop through the rows in the `randomMatrix`.
    for row in randomMatrix
        //@variable The average element value within the `row`.
        float rowAvg = row.avg()
        //@variable An upward arrow when the `rowAvg` is above 0.5, a downward arrow otherwise.
        string directionChar = rowAvg > 0.5 ? "⬆" : "⬇"
        // Add a "string" representing the `row` array, its average, and the `directionChar` to the `labelText`.
        labelText += str.format("Row: {0} Avg: {1} {2}\n", row, rowAvg, directionChar)

    // Draw a `label` displaying the `labelText` on the current bar.
    label.new(
         bar_index, 0, labelText, color = color.purple, textcolor = color.white, size = size.huge,
         style = label.style_label_center, textalign = text.align_left
     )
```

## Looping through matrices (cont. 4)

Working with [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) often entails iteratively accessing their elements, not just their rows and columns, typically using nested loops. For example, this code block uses an outer [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to iterate over row indices. The inner [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop iterates over column indices on each outer loop iteration and calls [matrix.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.get) to access an element:

```
for rowIndex = 0 to (myMatrix.rows() == 0 ? na : myMatrix.rows() - 1)
    for columnIndex = 0 to myMatrix.columns() - 1
        element = myMatrix.get(rowIndex, columnIndex)
```

Alternatively, a more convenient approach for this type of task is to use nested [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loops. The outer [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop in this code block retrieves each row [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) in a [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix), and the inner [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) statement [loops through that array](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md):

```
for rowArray in myMatrix
    for element in rowArray
```
