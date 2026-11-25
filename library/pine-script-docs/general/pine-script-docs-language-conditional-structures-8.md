---
title: "Conditional structures: ​once​ on the realtime bar (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/conditional-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Conditional structures: ​once​ on the realtime bar (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-9.md
---

# Conditional structures

> Source: https://www.tradingview.com/pine-script-docs/language/conditional-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Conditional structures: ​once​ on the realtime bar (cont. 1).

## ​once​ on the realtime bar (cont. 1)

The following example script demonstrates this behavior. It declares two different counter variables using the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword, so that their values persist across intrabar rollbacks. It increments these counters inside two [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) blocks. Both structures are inside an if barstate.isrealtime block so that they are active when the script starts executing on its first realtime bar. The first [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure uses an empty condition, so it increases its counter and logs its message on every tick of the first realtime bar. The second [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) block uses barstate.isconfirmed as its condition, so it increases its counter and logs its message only on the closing tick of the first realtime bar. We can see that both counters are zero on historical bars. On the first realtime bar on which the script executes, the on-close counter increments to 1 because the block that increments it runs only once, while the per-tick counter increases beyond 1 because its block runs several times during the bar. On subsequent bars, the values of both counters persist without incrementing, because the [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) blocks cannot run again. The log messages show the same behavior as the plots:

## ​once​ on the realtime bar (cont. 2)

```
//@version=6
indicator("`once` upon a realtime bar")

//@variable counts how many times the first `count` block executes per bar.
varip int realTimeCount = 0
//@variable counts how many times the second `count` block, which runs only on the closing tick, executes per bar.
varip int closingTickCount = 0

// Evaluate our `once` blocks only on realtime bars, so that a closed bar does not fire them once and forever.
if barstate.isrealtime
    // Fires on every tick of the first realtime bar on which the script executes.
    once
        realTimeCount += 1  // Increase the realtime count by one.
        log.info("Close > open on this tick.")  // Log a message.
    // Fires on the *closing tick* of the first realtime bar on which the script executes.
    once barstate.isconfirmed
        closingTickCount += 1  // Increase the closing count by one.
        log.info("🕛 Close > open on the closing tick.")  // Log a message.

// Plot both counts.
plot(realTimeCount,    "Once per realtime tick")
plot(closingTickCount, "Once per realtime bar", color.red)
// Plot a zero line.
hline(0, linestyle = hline.style_dotted)
```

Note that:
- If the counter variables are instead declared using the [var keyword](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), they both increment to 1 and remain there, because their values are rolled back after each realtime tick.

## Matching local block type requirement

When multiple local blocks are used in structures, the type of the return value of all its local blocks must match. This applies only if the structure is used to assign a value to a variable in a declaration, because a variable can only have one type, and if the statement returns two incompatible types in its branches, the variable type cannot be properly determined. If the structure is not assigned anywhere, its branches can return different values.

This code compiles fine because [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) and [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) are both of the float type:

```
x = if close > open
    close
else
    open
```

This code does not compile because the first local block returns a float value, while the second one returns a string, and the result of the if-statement is assigned to the x variable:

```
// Compilation error!
x = if close > open
    close
else
    "open"
```

[

Previous

#### Operators](/pine-script-docs/language/operators)[

Next

#### Loops](/pine-script-docs/language/loops)
