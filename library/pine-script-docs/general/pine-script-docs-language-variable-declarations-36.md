---
title: "Variable declarations: ​varip​ (cont. 8)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​varip​ (cont. 8)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-35.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-37.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​varip​ (cont. 8).

## ​varip​ (cont. 8)

It’s crucial to note that [strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) execute differently from indicators. By default, a strategy executes strictly once per bar, even on [realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). Therefore, [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variables in a strategy behave the same as [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) variables by default. However, users can change a strategy’s [calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to enable additional executions on [each realtime tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), [each historical tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), or [after order fills](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). These settings can cause a strategy’s [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variables to behave differently on both realtime and historical bars.

For example, the simple strategy below alternates between creating a long and short [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) on each execution. It also declares two persistent variables named counter1 and counter2 and increments their values by one with the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator. The first declaration uses [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var), and the second uses [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip). The script also colors the background of all realtime bars for visual reference:

## ​varip​ (cont. 9)

```
//@version=6
strategy("`varip` vs. `var` in strategies demo")

// This logic creates a new market order on each execution for demonstration purposes.
if strategy.position_size <= 0
    strategy.entry("Long", strategy.long)
else
    strategy.entry("Short", strategy.short)

//@variable A persistent variable whose value increases by one on each bar.
var int counter1 = 0
//@variable A persistent variable whose value increases by one on each execution.
varip int counter2 = 0

// The result of this operation does not vary with the strategy's calculation behavior.
// The variable's value consistently increases by one on each bar.
counter1 += 1

// By contrast, this operation's result does depend on the specified calculation behavior:
// - If the default behavior is used, the value increases by one on each bar, just like the value of `counter1`.
// - If recalculation on each tick is enabled, the value can increase by more than one on each realtime bar.
// - If recalculation after order fills is enabled, the value increases by four on each historical bar by default,
//   and by the number of new ticks on each realtime bar.
counter2 += 1

// Plot the values of the `counter1` and `counter2` variables for comparison.
plot(counter2, "`varip` counter", color.purple, 5)
plot(counter1, "`var` counter",   color.teal,   2)
// Highlight the background of realtime bars.
bgcolor(barstate.isrealtime ? color.new(color.orange, 80) : na, title = "Realtime bar highlight")
```

If we run the script with the default calculation behavior, the strategy executes only once on every closed bar. On realtime bars, it waits for each bar to close before performing a new execution. As such, the values of both variables consistently increment by the same amount across all bars and do not diverge:
