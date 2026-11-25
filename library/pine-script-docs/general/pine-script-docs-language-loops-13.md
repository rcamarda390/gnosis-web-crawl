---
title: "Loops: ​while​ loops"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: ​while​ loops."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-14.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: ​while​ loops.

## ​while​ loops

The [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop statement creates a condition-controlled loop, which uses a conditional expression to control the executions of its local block. The loop continues its iterations as long as the specified condition remains true.

Pine Script uses the following syntax to define a [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop:

```

[variables = | :=] while condition

    statements | continue | break

    return_expression
```

Where the condition in the loop’s header can be a literal, variable, expression, or function call that returns a “bool” value.

Refer to the [Common characteristics](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) section above for detailed information about the variables, statements, continue, break, and return_expression parts of the loop’s syntax.

A [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop’s header evaluates its condition before each iteration. Consequently, when the script modifies the condition within an iteration, the loop’s header reflects those changes on the next iteration.

Depending on the specified condition in the loop header, a [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop can behave similarly to a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop, continuing iteration until a counter variable reaches a specified limit. For example, the following script uses a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop and [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop to perform the same task. Both loops draw a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) displaying their respective counter value on each iteration:

## ​while​ loops (cont. 1)

```
//@version=6
indicator("`while` loop with a counter condition demo")

if barstate.islastconfirmedhistory
    // A `for` loop that creates blue labels displaying each `i` value.
    for i = 0 to 10
        label.new(
             bar_index + i, 0, str.tostring(i), color = color.blue, textcolor = color.white,
             size = size.large, style = label.style_label_down
         )

    //@variable An "int" to use as a counter within a `while` loop.
    int j = 0
    // A `while` loop that creates orange labels displaying each `j` value.
    while j <= 10
        label.new(
             bar_index + j, 0, str.tostring(j), color = color.orange, textcolor = color.white,
             size = size.large, style = label.style_label_up
         )
        // Update the `j` counter within the local block.
        j += 1
```

Note that:
- When a [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop uses count-based logic, it must explicitly manage the user-specified counter within the local block. In contrast, a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop increments its counter automatically.
- The script declares the variable the [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop uses as a counter outside the loop’s [scope](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), meaning its value is usable in additional calculations after the loop terminates.
- If this code did not increment the j variable within the [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop’s body, the value would never reach 10, meaning the loop would run indefinitely until causing a [runtime error](https://www.tradingview.com/pine-script-docs/error-messages/#loop-is-too-long--500-ms).
