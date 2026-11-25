---
title: "Colors: Constant colors (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/visuals/colors
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Colors: Constant colors (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors.md
  - by-subject/pine-script-docs/general/pine-script-docs-visuals-colors-3.md
---

# Colors

> Source: https://www.tradingview.com/pine-script-docs/visuals/colors · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Colors: Constant colors (cont. 1).

## Constant colors (cont. 1)

Note that:
- An alpha value of 99 in a hexadecimal color code is equivalent to 60% opacity, meaning the resulting color is 40% transparent.
- Transparency does not affect plot outputs in the status line, price scale, or Data Window. All these locations show the color with 0% transparency.

The colors in the previous script do not vary as the script executes bar to bar. Sometimes, however, colors need to be created as the script executes on each bar because they depend on conditions that are unknown at compile time, or when the script begins execution on bar zero. For those cases, programmers have two options:
1. Use conditional statements to select colors from a few pre-determined base colors.
1. Build new colors dynamically, by calculating them as the script executes bar to bar, to implement color gradients, for example.

## Conditional coloring

Let’s say you want to color a moving average in different colors, depending on some conditions you define. To do so, you can use a conditional statement that will select a different color for each of your states. Let’s start by coloring a moving average in a bull color when it’s rising, and in a bear color when it’s not:

```
//@version=6
indicator("Conditional colors", "", true)
int   lengthInput = input.int(20, "Length", minval = 2)
color maBullColorInput = input.color(color.green, "Bull")
color maBearColorInput = input.color(color.maroon, "Bear")
float ma = ta.sma(close, lengthInput)
// Define our states.
bool maRising  = ta.rising(ma, 1)
// Build our color.
color maColor = maRising ? maBullColorInput : maBearColorInput
plot(ma, "MA", maColor, 2)
```

Note that:
- We provide users of our script a selection of colors for our bull/bear colors.
- We define an maRising boolean variable which will hold true when the moving average is higher on the current bar than it was on the last.
- We define an maColor variable that is assigned one of our two colors, depending on the value of the maRising variable. We use the [ternary operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) to define our conditional expression.

You can also use conditional colors to avoid plotting under certain conditions. Here, we plot high and low pivots using a line, but we do not want to plot anything when a new pivot comes in, to avoid the joints that would otherwise appear in pivot transitions. To do so, we test for pivot changes and use [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) as the color value when a change is detected, so that no line is plotted on that bar:

## Conditional coloring (cont. 1)

```
//@version=6
indicator("Conditional colors", "", true)
int legsInput = input.int(5, "Pivot Legs", minval = 1)
color pHiColorInput = input.color(color.olive, "High pivots")
color pLoColorInput = input.color(color.orange, "Low pivots")
// Intialize the pivot level variables.
var float pHi = na
var float pLo = na
// When a new pivot is detected, save its value.
pHi := nz(ta.pivothigh(legsInput, legsInput), pHi)
pLo := nz(ta.pivotlow( legsInput, legsInput), pLo)
// When a new pivot is detected, do not plot a color.
plot(pHi, "High", ta.change(pHi) != 0 ? na : pHiColorInput, 2, plot.style_line)
plot(pLo, "Low",  ta.change(pLo) != 0 ? na : pLoColorInput, 2, plot.style_line)
```

To undertand how this code works, one must first know that [ta.pivothigh()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivothigh) and [ta.pivotlow()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.pivotlow), used as they are here without an argument to the source parameter, will return a value when they find a [high](https://www.tradingview.com/pine-script-reference/v6/#var_high)/[low](https://www.tradingview.com/pine-script-reference/v6/#var_low) pivot, otherwise they return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
