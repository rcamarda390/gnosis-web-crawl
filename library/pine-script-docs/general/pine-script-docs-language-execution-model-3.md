---
title: "Execution model: Bar-by-bar execution (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Bar-by-bar execution (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-4.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Bar-by-bar execution (cont. 2).

## Bar-by-bar execution (cont. 2)

NoteThe [scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md) of an expression is the part of the code where the script can access it. A script evaluates its global scope once per execution, i.e., on every bar. In contrast, it evaluates local scopes – such as the code inside [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), and [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) – zero, one, or several times per execution, depending on the logic.

Repeated code evaluation also applies to [variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md). By default, a script does not declare a variable only once throughout its runtime; the script re-declares that variable and assigns an initial value based on the current bar’s data during each new evaluation of its scope.

Let’s look at a simple example. The following script declares an x variable of the “int” [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) with an initial value of 0. Then, it increases the variable’s value by 10 with the addition assignment operator ([+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=)). The script calls [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) to display the value of x on each bar in a separate pane:

```
//@version=6
indicator("Repeated declarations demo")

//@variable A user-defined variable. The script declares this variable and initializes it to 0 on *every* execution.
int x = 0

// Increase the value of `x` by 10 on every bar.
x += 10

// Plot the value of `x`.
// Because `x` begins at 0 on every execution, and the script adds 10 to that value, the plotted value is always 10.
plot(x, "`x` value", color.blue, 3)
```

## Bar-by-bar execution (cont. 3)

As shown above, the script plots a value of 10 on every bar, because the x variable does not carry over from bar to bar; the script declares the variable repeatedly. On each bar, the script re-declares x with an initial value of 0, then adds 10 to that value, resulting in a final value of 10 for every plotted point.

Programmers can change the behavior of a variable, enabling it to persist and preserve updates to its value across bars, by including the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword in its declaration, as described in the [Declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section of the [Variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) page.

Below, we modify the previous script by adding [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) to the x declaration. Now, the script declares and initializes x only once – on the first bar – and that variable persists across all bars that follow. The script now plots a line that increases by 10 on each bar, because x preserves the result from each addition across the chart’s history. The value changes from 0 to 10 on the first bar, then to 20 on the second, and so on:

```
//@version=6
indicator("Persistent declarations demo")

//@variable A *persistent* variable. The script initializes this variable only on the *first execution*.
//          The variable preserves all changes to its value on each closed bar.
var int x = 0

// Increase the value of `x` by 10 on every bar.
x += 10

// Plot the `x` series on the chart.
// Because the script declares `x` using `var` and then increments its value, the value never resets to 0.
// The plotted value is 10 on the first bar, 20 on the next, and so on.
plot(x, "`x` series", color.blue, 3)
```
