---
title: "Debugging: Decomposing expressions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Decomposing expressions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-24.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Decomposing expressions.

## Decomposing expressions

One of the best practices for efficient debugging is to split expressions, especially those with multiple calculations or logical operations, into smaller parts assigned to separate variables. Decomposing expressions enables programmers to inspect each critical part individually, making it easier to verify calculations or logic and isolate potential issues in the code. Additionally, complex code broken down into smaller parts is typically simpler to read, maintain, and [profile](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md).

The following script calculates a custom oscillator representing the smoothed median change in the differences between the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price and two EMAs over different lengths. The script performs all the calculations in a single expression assigned to the osc variable. Then, it creates a compound condition in another expression assigned to the upSignal variable and uses that variable to trigger [order placement commands](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). The script plots the osc series as columns with different colors based on the upSignal value:

## Decomposing expressions (cont. 1)

```
//@version=6
strategy("Decomposing expressions demo")

//@variable The length used for the first part of the oscillator.
int length1Input = input.int(20)
//@variable The length used for the second part of the oscillator.
int length2Input = input.int(40)
//@variable Oscillator smoothing length.
int smoothingInput = input.int(10)

//@variable The maximum of `length1Input` and `length2Input`.
int maxLength = math.max(length1Input, length2Input)

//@variable The smoothed median change in the differences between `close` and two EMAs over different lengths.
float osc = ta.ema(
     math.avg(
         ta.change(close - ta.ema(close, length1Input), length1Input),
         ta.change(close - ta.ema(close, length2Input), length2Input)
     ), smoothingInput
 )

//@variable `true` if `osc` is positive, above the last two-bar average, and below twice the stdev for `maxLength` bars.
bool upSignal = osc < 2 * ta.stdev(osc, maxLength) and osc > 0 and math.avg(osc[1], osc[2]) < osc

// Plot the `osc` as columns colored based on the `upSignal`.
plot(osc, "Custom oscillator", upSignal ? color.aqua : color.gray, style = plot.style_columns)

// Place a "Buy" market order when `upSignal` is `true`, and a closing market order when it is `false`.
if upSignal
    strategy.entry("Buy", strategy.long)
else
    strategy.close("Buy")
```

Because the osc and upSignal values depend on multiple calculations and conditions, inspecting only the final values does not provide complete information about the script’s behaviors. To verify the script’s workings, we can decompose the expressions assigned to osc and upCondition into smaller parts and inspect them individually.

## Decomposing expressions (cont. 2)

The script version below declares several extra variables to hold different parts of the original osc and upCondition expressions. With this expanded structure, we can inspect each part of the calculations and logic step-by-step using various outputs. In this script, we included a single [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) call at the end that displays [formatted text](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) containing each variable’s information in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane:
