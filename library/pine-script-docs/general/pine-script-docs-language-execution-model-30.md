---
title: "Execution model: Time series (cont. 11)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Time series (cont. 11)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-31.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Time series (cont. 11).

## Time series (cont. 11)

Therefore, time series behave differently in global and local scopes: the historical buffers for global variables and expressions always contain committed data for consecutive past bars, whereas the buffers for local variables often contain an inconsistent history of committed data.

NoteFunction and method parameters have the same historical buffer behaviors as local variables. Each parameter in a function call has a unique buffer, and the system can add new data to that buffer only on a bar’s closing tick. If the script does not evaluate the function call on every closing tick, the buffers for its parameters contain an inconsistent history. This behavior applies even if the argument supplied to a parameter is a global variable.

If a script references the history of a global variable using an expression such as myVariable[1], the historical offset of 1 always refers to the confirmed myVariable value from the previous bar. Likewise, an expression such as myVariable[9] retrieves the variable’s value from nine bars back. Either expression consistently accesses the value corresponding to a specific number of bars back, because the runtime system commits a new value for that global variable on every bar.

## Time series (cont. 12)

In contrast, the result of using the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator on a local variable does not represent the value from a specific number of bars back. Instead, it represents the variable’s last committed value as of the bar at the specified offset. For instance, suppose myVariable is a local variable, and the script last evaluated the variable’s scope 10 bars before the current bar. A history-referencing operation with any offset from 1 to 9 on that variable – such as myVariable[1], myVariable[5], or myVariable[9] – returns the variable’s value from 10 bars back, because there is not a recent committed value after that point for the operator to access. This behavior often leads to unintended results. Therefore, to ensure consistency, we recommend using historical references only on variables or expressions that the script evaluates on every bar.

The following example demonstrates how a simple history-referencing operation behaves inside a user-defined function’s scope when a script does not call the function on every bar. The script below defines a custom upDownColor() function, which compares the current value of its source parameter to the last committed value (source[1]) on each call. The function returns [color.blue](https://www.tradingview.com/pine-script-reference/v6/#const_color.blue) if the current source value is higher than the previous value. Otherwise, it returns [color.orange](https://www.tradingview.com/pine-script-reference/v6/#const_color.orange).

## Time series (cont. 13)

The script uses this function conditionally, inside a [ternary operation](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md), to determine the color of a plot that shows the remainder from dividing [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) by a specified value. If the remainder variable’s value is nonzero, the operation calls upDownColor(remainder) to calculate the color (blue or orange). If the value is 0, the operation does not use the call and instead returns [color.gray](https://www.tradingview.com/pine-script-reference/v6/#const_color.gray). The remainder value increases on each bar, except for when it returns to 0 – causing the gray color. Therefore, a user might expect the plot’s color to be only blue or gray on every bar. However, the color changes to orange on each bar after the one where the color is gray, even though the remainder value on that bar is higher than the value on the previous bar:
