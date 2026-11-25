---
title: "Operators: Compound assignment operators"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Operators: Compound assignment operators."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-7.md
---

# Operators

> Source: https://www.tradingview.com/pine-script-docs/language/operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Operators: Compound assignment operators.

## Compound assignment operators

A compound assignment operator combines an [arithmetic operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) with the [reassignment operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). It provides a shorthand way to perform an arithmetic calculation on a variable and then assign the result back to that same variable.

For example, counter += 1 adds 1 to the current value of a counter variable and assigns the new incremented value back to counter. This operation is equivalent to counter := counter + 1. Note that a variable must be declared before a script can use a compound assignment operator on it.

There are five compound assignment operators in Pine Script:

|  Operator |  Meaning |
|  += |  Addition assignment and string concatenation |
|  -= |  Subtraction assignment |
|  *= |  Multiplication assignment |
|  /= |  Division assignment |
|  %= |  Modulo (remainder after division) assignment |

This example executes various compound assignment operations on one “float” variable, x, and traces how each operation changes the variable’s stored value. The script draws a [table](https://www.tradingview.com/pine-script-docs/concepts/tables/) to show each operation and its resulting value of x after reassignment. A [float input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) can change the initial value assigned to x, which in turn changes the result of each row’s calculation:

## Compound assignment operators (cont. 1)

```
//@version=6
indicator("Compound assignment operators demo")

//@variable The initial value assigned to the `x` variable.
float initialInput = input.float(12, "Initial value of `x`", minval = 0)

//@variable A `table` that displays the executed operations and traces their results on the `x` variable.
var table resultsTable = table.new(position.middle_center, 3, 7, color.white, color.black, 1, color.white, 2)

//@function Initializes a `resultsTable` row to show an `operation` and the resulting `x` variable value.
displayResult(int rowID, string operation, string description, float x, bool initialRow = false) =>
    //@variable Is yellow only for initial row. Otherwise, alternates row colors: blue if `rowID` is even, white if odd.
    color rowColor = initialRow ? color.yellow : rowID % 2 == 0 ? color.rgb(33, 149, 243, 75) : color.white
    // Display the `operation` in the row's first cell.
    resultsTable.cell(0, rowID, operation, bgcolor = rowColor, text_font_family = font.family_monospace)
    // Display the operation's `description` in the row's second cell.
    resultsTable.cell(1, rowID, description, bgcolor = rowColor, text_halign = text.align_left)
    // Show the result of the `operation` on the `x` variable by outputting its current value in the row's third cell.
    resultsTable.cell(2, rowID, str.format(" x = {0}", x), bgcolor = rowColor, text_halign = text.align_left)

if barstate.islastconfirmedhistory
    // Display the table's header cells.
    resultsTable.cell(0, 0, "OPERATION")
    resultsTable.cell(1, 0, "DESCRIPTION")
    resultsTable.cell(2, 0, "RESULT")

    // Declare and initialize the `x` variable, and display an initial row in the table to show its starting value.
    float x = initialInput
    displayResult(1, "float x = initialInput", "Declares \"float\" variable `x` and initializes to input value", x, true)

    // Execute various compound assignments successively on `x`, displaying each operation and its result in the table.
    x += 6
    displayResult(2, "x += 6", "Adds 6 to `x` and reassigns result", x)
    x -= 3
    displayResult(3, "x -= 3", "Subtracts 3 from `x` and reassigns result", x)
    x *= 4
    displayResult(4, "x *= 4", "Multiplies `x` by 4 and reassigns result", x)
    x /= 8
    displayResult(5, "x /= 8", "Divides `x` by 8 and reassigns result", x)
    x %= 5
    displayResult(6, "x %= 5", "Calculates remainder of dividing `x` by 5 and reassigns result", x)
```
