---
title: "Variable declarations: Shadowing"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Shadowing."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-23.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Shadowing.

## Shadowing

Variable shadowing refers to the behavior in which a variable in a specific scope prevents access to a variable with the same name in an outer scope. If a script declares a variable within an inner scope and assigns it the same identifier as a variable declared before it in an outer scope, the script cannot use the identifier to access the outer variable while executing the rest of the inner scope. In other words, the inner variable shadows the outer variable.

In most cases, variable shadowing is unintentional. It typically occurs in parts of a script where the programmer intends to [reassign](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) a variable instead of creating a new one. Therefore, the compiler displays a warning in the Pine Editor to inform the programmer when it detects a local variable that shadows an outer-scope variable.

Consider the following script, which checks for engulfing candlestick patterns on the chart. It declares a global variable named isEngulf with an initial conditional value of true or false. Then, the script uses the isEngulf identifier in an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure to filter the condition using criteria based on [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md), and draws a diamond [label](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) if the filtered condition remains true. Lastly, the script uses the identifier in a [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) call to highlight bars in yellow or orange if the global variable’s value is true.

A newcomer to Pine might expect the script to color the same bars for which it also draws a label, and not others. However, the script colors every bar where the expression on line 16 returns true, and the inputs intended to filter the condition do not affect that output:

## Shadowing (cont. 1)

```
//@version=6
indicator("Shadowing demo", overlay = true, max_labels_count = 500)

// Declare "input" variables specifying allowed directions, and whether only strong patterns appear in the result.
bool bullInput       = input.bool(true,  "Include bullish patterns")
bool bearInput       = input.bool(false, "Include bearish patterns")
bool showStrongInput = input.bool(true,  "Show strong patterns only")

// Declare variables to store candle body information for pattern detection.
float bodyLow   = math.min(close, open)
float bodyHigh  = math.max(close, open)
float bodyDir   = math.sign(close - open)
float bodyRange = bodyHigh - bodyLow

//@variable Holds a "bool" value indicating whether an engulfing pattern is detected on the current bar.
bool isEngulf = (
    bodyDir != bodyDir[1] and bodyLow <= bodyLow[1] and bodyHigh >= bodyHigh[1] and bodyRange > bodyRange[1]
)

if isEngulf
    // The following statement *does not* modify the variable declared on line 16.
    // Instead, it declares a *new local variable* named `isEngulf`, causing a compiler warning. After the
    // declaration, the local variable *shadows* the global variable with the same name, making that variable
    // *inaccessible* to all code that follows in the enclosing `if` structure's local block.
    isEngulf = switch bodyDir
        1  => bullInput and (showStrongInput ? bodyHigh >= high[1] : true)
        -1 => bearInput and (showStrongInput ? bodyLow  <= low[1] : true)
    // `isEngulf` in this nested `if` statement refers to the *local* variable above, **not** the one from line 16.
    if isEngulf
        label.new(bar_index, bodyDir == 1 ? low : high, style = label.style_diamond, size = size.small)

// This call colors *all* bars with an engulfing pattern, regardless of the specified inputs,
// because the `isEngulf` identifier here refers to the *global* variable, and that variable is *not* affected by
// the `if` structure's logic.
barcolor(isEngulf ? (bodyDir == 1 ? color.yellow : color.orange) : na, title = "Engulfing bar color")
```
