---
title: "Techniques: How can I save a value when an event occurs?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I save a value when an event occurs?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-12.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I save a value when an event occurs?.

## How can I save a value when an event occurs?

To save a value when an event occurs, use a persistent variable. Scripts declare persistent variables by using the [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) keyword. Such variables are initialized only once, at [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) zero, instead of on each bar, and maintain the same value after that unless changed.

In the following example script, the [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) keyword allows the priceAtCross variable to maintain its value between bars until a crossover event occurs, when the script updates the variable with the current close price. The [:=](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) reassignment operator ensures that the global variable priceAtCross is modified. Using the [=](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) assignment operator instead would create a new local variable that is inaccessible outside the [if](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) block. The new local variable would have the same name as the global variable, which is called shadowing. The compiler warns about shadow variables.

```
//@version=6
indicator("Save a value when an event occurs", "", true)
float hiHi = ta.highest(high, 5)[1]
var float priceAtCross = na
if ta.crossover(close, hiHi)  // When a crossover occurs, assign the current close price to `priceAtCross`.
    priceAtCross := close
plot(hiHi)
plot(priceAtCross, "Price At Cross", color.orange, 3, plot.style_circles)
```

## How can I count touches of a specific level?

The most efficient way to count touches of a specific level is by tracking the series on each bar. A robust approach requires maintaining separate tallies for up and down bar touches and taking into account any gaps across the level. Using loops instead would be inefficient and impractical in this case.

The following example script records a value of 1 in a series whenever a touch occurs, and uses the [math.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.sum) function to count these instances within the last touchesLengthInput bars. This script displays the median and touches on the chart using the force_overlay parameter of the plot*() functions, and displays the count in a separate pane.
