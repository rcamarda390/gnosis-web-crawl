---
title: "Conditional structures: ​once​ structure (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/conditional-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Conditional structures: ​once​ structure (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-8.md
---

# Conditional structures

> Source: https://www.tradingview.com/pine-script-docs/language/conditional-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Conditional structures: ​once​ structure (cont. 2).

## ​once​ structure (cont. 2)

The following example script demonstrates this limitation. The first structure correctly reassigns a “string” variable inside a [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) block. The second structure uses an [if structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) and a Boolean flag to emulate a [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) block; it returns a value that is additively assigned to the same “string” variable. The third structure is commented out. It attempts to return a string from a [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) block and additively assign it the same “string” variable as the previous structures. Uncommenting this third structure causes a compilation error, because a [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure cannot return usable values. When the script is in a form that compiles, it displays the final string in a label:

## ​once​ structure (cont. 3)

```
//@version=6
indicator("`once` compilation error demo", overlay = true)

//@variable The text to display in the label.
var string txt = ""

// Structure 1: Assign a success message to the `txt` variable once, *inside* the `once` structure.
once close > open
    txt := "Structure 1 works."

//@variable A flag indicating whether Structure 2 fired.
var bool condition2Fired = false
// Structure 2: If this condition has not fired before, set the `condition2Fired` flag to `true` and return a
// success message.
txt += if close > open and not condition2Fired
    condition2Fired := true  // Set the flag.
    "\nStructure 2 works."   // Return a string. It is appended to the `txt` variable's value.

// // Uncommenting this section causes a compilation error, because it attempts to use the returned value from
// // the `once` structure, and `once` structures cannot return values.
// txt += once close > open
//     txt := "\nStructure 3 works."

// Draw a label on the last bar showing the `txt` string.
if barstate.islast
    label.new(bar_index + 1, open, txt, style = label.style_label_left)
```

## ​once​ on the realtime bar

On the live realtime bar, a [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure that has not yet fired is evaluated on each tick. If the structure’s condition is true, its statements are executed. However, unless that tick is the closing tick of the bar, the structure’s state is reset by Pine’s rollback process on the bar’s next tick. If the structure’s condition is true on a subsequent tick of the same bar, its statements are executed again.

In this way, a [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure can execute its statements multiple times on one realtime bar.

The block must execute on a bar’s closing tick in order to make the [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure inactive. An inactive [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure never executes its statements again.

This behavior can affect code that is not reset by rollback, including [varip variables](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), function calls that create [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), [strategy](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) commands, and [alert() calls](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md). Refer to the [Executions on realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section of our User Manual for advanced details about rollback and its exceptions.

If a script uses code that is not reset by rollback, one way to prevent multiple executions of a [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure is to append and barstate.isconfirmed to its condition. This addition means that the condition can be true only on the closing tick of a realtime bar, or on a historical bar.
