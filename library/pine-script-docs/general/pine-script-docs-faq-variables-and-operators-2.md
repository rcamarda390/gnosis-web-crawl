---
title: "Variables and operators: What is ​varip​ used for?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/variables-and-operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variables and operators: What is ​varip​ used for?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-variables-and-operators.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-variables-and-operators-3.md
---

# Variables and operators

> Source: https://www.tradingview.com/pine-script-docs/faq/variables-and-operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variables and operators: What is ​varip​ used for?.

## What is ​varip​ used for?

The [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword declares variables whose values persist within the same realtime bar. This contrasts with the typical mode of Pine’s [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), where variables are reset to their last committed value with each realtime script execution, potentially many times in each bar.

Recall that the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword allows a variable to retain its value from bar to bar – however, the value still resets on each script execution within a bar. The [varip](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) keyword takes this persistence a step further and escapes the [rollback process](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), or re-initialization, on each price update within the same realtime bar.

As a result, [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) (which stands for "variable intrabar persist") variables can perform calculations that span across executions in the same bar. For example, they can track the number of realtime updates that occur within a realtime bar.

It’s important to note that [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) only affects the behavior of code on realtime bars, not historical ones. Therefore, backtest results on strategies based on [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variables might not accurately reflect the behavior of those historical bars. Similarly, calculations on historical bars won’t reproduce the script’s realtime behavior.

## What is ​varip​ used for? (cont. 1)

To distinguish between [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) and [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip), add the following script to a live market symbol. With realtime updates, the varip plot increments within a bar on each price update, whereas the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) plot stays constant within a bar:

```
//@version=6
indicator("varip vs var demo")

// `var`  : Retains value across bars, resets on intrabar price updates.
// 'varip': Retains value across bars and across intrabar price updates within a realtime bar.
var   int varCount   = -1
varip int varipCount = -1

// Increment `varCount` on each bar and `varipCount` on each intrabar price update.
varCount   += 1
varipCount += 1

// Plot values for comparison.
plot(varCount,   "var counter",   color.fuchsia, 4)
plot(varipCount, "varip counter", color.lime)
```

Note that:
- Both plots in the above script are the same for historical bars, because there are no intrabar updates on historical bars.

## What’s the difference between ​==​, ​=​, and ​:=​?

The [= operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) declares and initializes variables, assigning a specific value to a named variable. For example, a = 0 sets the variable a to hold the value 0.

The [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) property reassigns values to existing variables. For instance, if a script declared int a = 1, a subsequent line a := 2 updates the value of a to 2, which is possible because integer variables are mutable, or changeable.

Finally, the [==](https://www.tradingview.com/pine-script-reference/v6/#op_==) operator is a [comparison operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). It checks the equality between two values, returning a [Boolean](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) (true/false) result. For instance, a == b is true if a and b hold the same value. The opposite operator is [!=](https://www.tradingview.com/pine-script-reference/v6/#op_!=), which is true if the two variables are not equal.

The following script initializes two variables a and b, reassigs a, and then performs and plots equality comparisons.
