---
title: "Loops: Keywords and return expressions (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Keywords and return expressions (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-8.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Keywords and return expressions (cont. 1).

## Keywords and return expressions (cont. 1)

If a loop skips parts of iterations or stops prematurely due to a continue or break statement, it returns the values and references from the last iteration where the script evaluated the return expression. If the script did not evaluate the return expression across any of the loop’s iterations, the loop returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) results for all non-void types.

The example below selectively displays numbers from an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) within a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on the last historical bar. It uses a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to iterate through the array’s elements and build a “string” to use as the displayed text. The loop’s body contains an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement that controls the flow of specific iterations. If the number in the current iteration is 8, the script immediately exits the loop using the break keyword. Otherwise, if the number is even, it skips the rest of the current iteration and moves to the next one using the continue keyword.

If neither of the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement’s conditions occur, the script evaluates the last expression within the loop’s body (i.e., the return expression), which converts the current number to a “string” and concatenates the result with the tempString value. The loop returns the last evaluated result from this expression after termination. The script assigns the returned value to the finalLabelText variable and uses that variable as the text argument in the [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) call:

## Keywords and return expressions (cont. 2)

```
//@version=6
indicator("Loop keywords and variable assignment demo")

//@variable An `array` of arbitrary "int" values to selectively convert to "string" and display in a `label`.
var array<int> randomArray = array.from(1, 5, 2, -3, 14, 7, 9, 8, 15, 12)

// Label creation logic.
if barstate.islastconfirmedhistory
    //@variable A "string" containing representations of selected values from the `randomArray`.
    string tempString = ""
    //@variable The final text to display in the `label`. The `for..in` loop returns the result after it terminates.
    string finalLabelText = for number in randomArray
        // Stop the current iteration and exit the loop if the `number` from the `randomArray` is 8.
        if number == 8
            break
        // Skip the rest of the current iteration and proceed to the next iteration if the `number` is even.
        else if number % 2 == 0
            continue
        // Convert the `number` to a "string", append ", ", and concatenate the result with the current `tempString`.
        // This code represents the loop's return expression.
        tempString += str.tostring(number) + ", "

    // Display the value of the `finalLabelText` within a `label` on the current bar.
    label.new(bar_index, 0, finalLabelText, color = color.blue, textcolor = color.white, size = size.huge)
```

## Keywords and return expressions (cont. 3)

Note that:
- The [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) displays only odd numbers from the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) because the script does not reassign the tempString when the loop iteration’s number is even. However, it does not include the last odd number from the array (15) because the loop stops when number == 8, preventing iteration over the remaining randomArray elements.
- When the script exits the loop due to the break keyword, the loop’s return value becomes the last evaluated result from the tempString reassignment expression. In this case, the last time that code executes is on the iteration where number == 9.
