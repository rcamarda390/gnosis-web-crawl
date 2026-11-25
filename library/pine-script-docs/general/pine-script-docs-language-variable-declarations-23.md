---
title: "Variable declarations: Shadowing (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Shadowing (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-24.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Shadowing (cont. 2).

## Shadowing (cont. 2)

This behavior occurs because the script uses the [=](https://www.tradingview.com/pine-script-reference/v6/#op_=) operator with the isEngulf identifier inside the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure, then uses the identifier further in the local block to specify the condition that controls the label drawings. That [=](https://www.tradingview.com/pine-script-reference/v6/#op_=) operation declares a new, local variable named isEngulf, and the new variable shadows the global variable declared on line 16. Consequently, the logic of the structure does not affect the value of the global isEngulf variable. The compiler also displays a warning on line 25 in the code, where the local isEngulf declaration occurs.

We can align the script’s visuals and resolve the compiler warning by replacing the [=](https://www.tradingview.com/pine-script-reference/v6/#op_=) operator with the [reassignment operator (:=)](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) in the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure. This simple change causes the script to reassign the global isEngulf variable using the [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) statement’s result rather than creating a new local variable. Because the script directly changes the value of the global variable in the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure and uses that variable to control both the label and the bar color, both outputs now occur on the same recent bars:

## Shadowing (cont. 3)

```
//@version=6
indicator("Avoiding shadowing demo", overlay = true, max_labels_count = 500)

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
    // This statement uses the `:=` operator instead of the `=` operator. Now, the script directly modifies the
    // global variable from line 16 instead of creating a new variable that shadows it.
    isEngulf := switch bodyDir
        1  => bullInput and (showStrongInput ? bodyHigh >= high[1] : true)
        -1 => bearInput and (showStrongInput ? bodyLow  <= low[1] : true)
    // `isEngulf` in this nested statement now refers to the global variable.
    if isEngulf
        label.new(bar_index, bodyDir == 1 ? low : high, style = label.style_diamond, size = size.small)

// Now that the `if` structure modifies the global `isEngulf` variable, this call colors the same recent bars where
// a label drawing occurs.
barcolor(isEngulf ? (bodyDir == 1 ? color.yellow : color.orange) : na, title = "Engulfing bar color")
```
