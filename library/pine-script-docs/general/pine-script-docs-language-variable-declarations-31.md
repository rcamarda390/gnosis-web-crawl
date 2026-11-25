---
title: "Variable declarations: ​var​ (cont. 8)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​var​ (cont. 8)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-30.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-32.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​var​ (cont. 8).

## ​var​ (cont. 8)

Note that:
- The [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on each bar where the local scope does not execute. Therefore, the globalVar variable stores a value other than [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) only on each 10th bar.
- If we remove [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) from the localVar variable declaration, causing it to use the [default](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) declaration mode, the script plots a consistent value of 1 on each 10th bar, and [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on other bars. The result changes because each execution of the scope reinitializes the value to -1, and multiplying that value by -1 results in a value of 1.

It’s important to note that local variables declared using [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) inside [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) behave very differently from those declared using the [default](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) declaration mode. If a local variable in a loop uses the default mode, the script reinitializes it on every iteration. By contrast, if the local declaration uses [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var), the variable remains initialized after the first loop iteration on a bar’s closing tick. From that point onward, it persists and preserves changes to its data from each iteration on the closing ticks of subsequent bars.

## ​var​ (cont. 9)

For example, the following script declares two local variables inside the body of a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that performs five iterations. The local1 variable declaration uses the default declaration mode, and the local2 declaration uses the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword. The loop [reassigns](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) a value of 0 to the local2 variable on the first iteration, then increments the values of both variables by one on every iteration. The loop returns a tuple containing both values when it ends, and the script uses a [tuple declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) to create global variables that store the returned values for its plots:

## ​var​ (cont. 10)

```
//@version=6
indicator("Persistent loop variable demo")

// Declare two global variables to store the values of the `local1` and `local2` variables returned
// after the loop's final iteration.
[global1, global2] = for i = 1 to 5
    //@variable A local variable declared using the default mode.
    //          The script reinitializes this variable to 0 on *every* loop iteration.
    int local1 = 0
    //@variable A local variable declared using `varip`.
    //          This variable remains initialized after the first loop iteration.
    var int local2 = 0
    // On the first iteration, reset the `local2` variable's value to 0. Without this statement, the value would
    // continue to increase across bars.
    if i == 1
        local2 := 0
    // Because the `local1` variable consistently resets to 0 before this operation,
    // its final value is 1 on each iteration.
    local1 += 1
    // By contrast, the `local2` variable does not reset to its previous state on each iteration. The operation on the
    // first iteration changes the value to 1, the operation on the second changes the value to 2, and so on.
    local2 += 1
    // Return both variables' values in a tuple for plotting.
    [local1, local2]

// Plot the values saved to `global1` and `global2`, which equal those of `local1` and `local2`, on the chart.
plot(global1, "Non-persistent", color.blue,   3)
plot(global2, "Persistent",     color.orange, 3)
```
