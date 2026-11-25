---
title: "Variable declarations: Default (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Default (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-27.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Default (cont. 1).

## Default (cont. 1)

```
//@version=6
indicator("Default declaration mode demo")

// This declaration does not use `var` or `varip`.
// Therefore, the script reinitializes the variable to 0 on every execution.
int count = 0

// Increment the `count` variable by one. Because the variable resets to 0, this operation consistently reassigns it
// a value of 1.
count += 1

// Plot the variable's final value.
plot(count, "Constant value", color.blue, 3)
```

Although a variable that uses the default declaration mode does not persist across executions, Pine’s runtime system commits (saves) a script’s calculated data from each execution on a bar’s closing tick, including the data for all the script’s variables, to internal [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) structures. Scripts can access a variable’s previous saved values or references (IDs) by using the [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or the [built-in functions](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) that retrieve history internally.

For example, the script version below retrieves the last saved value of the count variable from one bar back using the expression nz(count[1]), then increments that value by one and reassigns the result to the count variable on the current bar using the [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operator. The plot now shows a value that increases by one on each bar rather than remaining at a constant value, because the final value of the count variable on each bar is one greater than the retrieved value for the previous bar:

## Default (cont. 2)

```
//@version=6
indicator("Using past values of a variable demo")

// This declaration does not use `var` or `varip`.
// Therefore, the script reinitializes the variable to 0 on every execution.
int count = 0

// Retrieve the value of the `count` variable from the previous bar, or 0 if it is not available, add 1 to that value,
// then reassign the result to the `count` variable on the current bar. The script accesses this result with
// the `count[1]` operation while executing on the next bar.
// Therefore, the current value of the variable is always one greater than the value on the previous bar.
count := nz(count[1]) + 1

// Plot the variable's final value.
plot(count, "Bar counter", color.blue, 3)
```

Note that:
- The expression count[1] returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on the first bar of the dataset, because there is no previous bar for the script to access at that point. Therefore, we use the [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) function to replace [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) with 0 in the calculation. See the [na value](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn more.
- A simpler way to achieve the same plotted result is to add [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) to the counter variable declaration in the previous example script. See the [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section to learn more.

## Default (cont. 3)

NoteAlthough the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator can retrieve [reference-type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) IDs for previous bars, scripts cannot modify all types of historical objects. For example, a script cannot modify a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that it accesses using an ID retrieved for a previous bar. To maintain and update collections across bars, the simplest approach is to declare persistent variables to store their IDs. The [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section below includes a basic example.
