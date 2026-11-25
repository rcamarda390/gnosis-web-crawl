---
title: "Variable declarations: ​varip​ (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​varip​ (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-33.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-35.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​varip​ (cont. 4).

## ​varip​ (cont. 4)

```
//@version=6
indicator("Persistence across ticks demo")

//@variable A persistent variable whose value increases by one on each bar.
var int counter1 = 0
//@variable A persistent variable whose value increases by one on each execution.
varip int counter2 = 0

// Increase the `counter1` variable's value by one on each execution. If the current bar is open, the
// system resets the variable to its previous state before the next execution.
// Regardless of how many times the script executes on a realtime bar, the variable's final value for that bar is
// only one greater than the value on the previous bar.
counter1 += 1

// Increase the `counter2` variable's value by one on each execution. Unlike the `counter1` variable, the `counter2`
// variable does not reset. If the bar is open, the new value persists into the next execution.
// Therefore, if five executions occur on a realtime bar, the variable's final value for that bar is five greater
// than the value on the previous bar.
counter2 += 1

// Plot the values of the two variables on the chart. Both plots show the same value on historical bars,
// but they can differ on realtime bars when the script executes more than once per bar.
plot(counter2, "`varip` counter", color.purple, 5)
plot(counter1, "`var` counter",   color.teal,   2)
// Highlight the background of realtime bars for visual reference.
bgcolor(barstate.isrealtime ? color.new(color.orange, 80) : na, title = "Realtime bar highlight")
```

While running on historical bars, the script executes once on each bar’s closing tick. Therefore, the values of both variables consistently increase by one on each bar in that part of the dataset, and the plots for the two variables show the same results. Then, when the script reaches realtime bars, the two plots begin to diverge.

## ​varip​ (cont. 5)

The script executes multiple times on each realtime bar – once for each new tick – to calculate the bar’s results using the latest available data. The [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operations on each execution increase the values of both variables by one. However, while the current bar is open, the change to the counter1 variable resets before each new execution. The variable preserves only the change that occurs on the bar’s closing tick. Therefore, the variable’s final value increases by only one on each realtime bar, just like it does on historical bars.

By contrast, the counter2 variable, declared using [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip), does not revert to a previous state on any execution. With each new tick in an open realtime bar, the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operation increases the variable’s value by one, and the new value for the variable persists into the execution on the next tick. Therefore, the variable’s final value for each realtime bar increases by the number of ticks that are available for that bar:

When using the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword to declare variables that access objects of built-in [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), including [chart points](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of value types, changes to the values stored by those objects also persist across each tick without resetting to a previous state.
