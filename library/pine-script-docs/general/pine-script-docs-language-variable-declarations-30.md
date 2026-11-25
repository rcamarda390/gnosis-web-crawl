---
title: "Variable declarations: ​var​ (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​var​ (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-31.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​var​ (cont. 6).

## ​var​ (cont. 6)

Note that:
- Programmers can observe the performance difference between these scripts by analyzing them with the [Pine Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) on the historical and realtime bars of an intraday chart.
- It is possible to search the built-in [line.all](https://www.tradingview.com/pine-script-reference/v6/#var_line.all) array to access the last drawn line instead of using a persistent variable. However, that approach requires checking the array’s size with the [array.size()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.size) function and using the [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) or [array.last()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.last) function to retrieve the latest [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) ID. These extra steps require more resources than maintaining a persistent ID with a [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) variable and updating the referenced line’s data across specific bars.

Scripts can use the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to declare variables in global or local [scopes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md). If a [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) variable declaration is in a local scope, such as within a [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), that variable persists across each execution of the scope and preserves changes that occur on a bar’s closing tick. The variable does not reset to its initial state on bars where the scope does not execute.

## ​var​ (cont. 7)

For example, the script below declares a persistent local variable named localVar with an initial value of -1 inside the scope of an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure. The structure’s local code executes once every 10 bars. After initializing the persistent variable, the structure uses the [*=](https://www.tradingview.com/pine-script-reference/v6/#op_*=) operator to multiply the variable’s current value by -1 and reassign it. The script assigns the local variable’s value to a variable in the global scope named globalVar and plots the result on the chart. Because the localVar variable persists without resetting to its initial value, the plotted results on each 10th bar alternate between -1 and 1:

```
//@version=6
indicator("Persistent local variable demo")

//@variable Stores the value of the `localVar` variable on each 10th bar, and `na` on other bars.
int globalVar = if bar_index % 10 == 0
    //@variable A persistent local variable initialized to -1 and then modified across bars.
    //          This variable persists across bars after initialization, even when the scope does not execute.
    var int localVar = -1
    // Multiply the local variable's value by -1 and reassign it using the result.
    // If the current value is -1, it changes to 1. If 1, it changes to -1.
    // The structure returns the result of this operation only on bars where the scope executes.
    localVar *= -1

// Plot the value of the `globalVar` variable.
plot(globalVar, "Alternating value from local scope", color.teal, 3)
```
