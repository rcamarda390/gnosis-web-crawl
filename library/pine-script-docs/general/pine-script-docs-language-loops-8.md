---
title: "Loops: ​for​ loops"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: ​for​ loops."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-9.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: ​for​ loops.

## ​for​ loops

The [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop statement creates a count-controlled loop, which uses a counter variable to manage the iterative executions of its local code block. The counter starts at a predefined initial value, and the loop increments or decrements the counter by a fixed amount after each iteration. The loop stops its iterations after the counter reaches a specified final value.

Pine Script uses the following syntax to define a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop:

```

[variables = | :=] for counter = from_num to to_num [by step_num]

    statements | continue | break

    return_expression
```

Where the following parts define the loop header:
- counter represents the counter variable, which can be any valid identifier. The loop increments or decrements this variable’s value from the initial value (from_num) to the final value (to_num) by a fixed amount (step_num) after each iteration. The last possible iteration occurs when the variable’s value reaches the to_num value.
- from_num is the counter variable’s initial value on the first iteration.
- to_num is the final counter value for which the loop’s header allows a new iteration. The loop adjusts the counter value by the step_num amount until it reaches or passes this value. If the script modifies the to_num during a loop iteration, the loop header uses the new value to control the allowed subsequent iterations.
- step_num is a positive value representing the amount by which the counter value increases or decreases until it reaches or passes the to_num value. If the from_num value is greater than the initial to_num value, the loop subtracts this amount from the counter value after each iteration. Otherwise, the loop adds this amount after each iteration. The default is 1.

## ​for​ loops (cont. 1)

Refer to the [Common characteristics](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) section above for detailed information about the variables, statements, continue, break, and return_expression parts of the loop’s syntax.

This simple script demonstrates a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that draws several [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) at future bar indices during its execution on the last historical chart bar. The loop’s counter starts at 0, then increases by 1 until it reaches a value of 10, at which point the final iteration occurs:

```
//@version=6
indicator("Simple `for` loop demo")

if barstate.islastconfirmedhistory
    // Define a `for` loop that iterates from `i == 0` to `i == 10` by 1 (11 total iterations).
    for i = 0 to 10
        // Draw a new label `i` bars ahead of the current bar.
        label.new(bar_index + i, 0, str.tostring(i), textcolor = color.white, size = size.large)
```

Note that:
- The i variable represents the loop’s counter. This variable is local to the loop’s [scope](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), meaning no outer scopes can access it. The code uses the variable within the loop’s body to determine the location and text of each [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) drawing.
- Programmers often use i, j, and k as loop counter identifiers. However, any valid variable name is allowed. For example, this code behaves the same if we name the counter offset instead of i.
- The [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop structure automatically manages the counter variable. We do not need to define code in the loop’s body to increment its value.
