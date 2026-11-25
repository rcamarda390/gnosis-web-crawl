---
title: "Conditional structures: ​once​ structure"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/conditional-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Conditional structures: ​once​ structure."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-7.md
---

# Conditional structures

> Source: https://www.tradingview.com/pine-script-docs/language/conditional-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Conditional structures: ​once​ structure.

## ​once​ structure

Unlike the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) and [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structures, which are evaluated on every execution of their containing scope, the [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure is evaluated only once, when its condition is true for the first time, and then never again after that. See the [once on the realtime bar](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) section below for details of the behavior of the [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure on the realtime bar, where it can fire more than once.

The [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure has the following syntax:

```

once [<condition>]

    <statements>
```

where:
- <condition> is an optional parameter, true by default, that takes an argument of type “series bool”. This conditional expression controls the structure’s execution. The structure executes its local block when the expression evaluates to true. It prevents additional executions of the block after the condition is true for the first time on a closed bar.
- <statements> is the block of statements and expressions that execute when the condition evaluates to true. The block must be indented by four spaces or a single tab.

The following example uses the [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure to draw a label the first time that price closes above a moving average. It also draws another label on the same condition, with equivalent code using an [if structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) and a Boolean flag:

## ​once​ structure (cont. 1)

```
//@version=6
indicator("`once` simple demo", overlay = true)

//@variable The simple moving average of `close` prices, using the input length.
mySMA = ta.sma(close, 20)

//@function Prints a label above or below the current bar at a given price with the supplied text.
printLabel(float y, string txt, bool isAbove = true) =>
    label.new(bar_index, y, txt, xloc.bar_index, yloc.price, #2195f382,
      isAbove ? label.style_label_down : label.style_label_up, chart.fg_color)

// The first time price closes above the SMA, print a label.
once close > mySMA
    printLabel(mySMA, "First close above\nthe moving average\ndetected using `once`.")

//@variable This persistent flag is `true` if we have printed a label; `false` otherwise.
var bool printedLabel = false
// The first time price closes above the SMA, print a label.
if close > mySMA and printedLabel == false
    printLabel(mySMA, "First close above \nthe moving average\ndetected using `if` plus a flag.", false)
    printedLabel := true  // Set the flag so that this `if` structure does not fire again.

// Plot the SMA line.
plot(mySMA)
```

Note that:
- The equivalent logic using the [if structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) and a Boolean flag achieves the same result, but uses more code and is less performant.

Unlike the other conditional structures, the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) and [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structures, the [once](https://www.tradingview.com/pine-script-reference/v6/#kw_once) structure does not return usable values. Scripts cannot assign a once statement or a call to a function that ends with a once statement to a variable or a tuple of variables.
