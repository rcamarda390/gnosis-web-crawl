---
title: "Variables and operators"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/variables-and-operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variables and operators."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-variables-and-operators-2.md
---

# Variables and operators

> Source: https://www.tradingview.com/pine-script-docs/faq/variables-and-operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variables and operators.

## What is the variable name for the current price?

In Pine Script®, the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable represents the current price. It provides the closing price of each historical bar, and, for indicator scripts, the current price of the most recent realtime bar. The [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value of an open bar can change on each tick to reflect the latest price.

Strategy scripts usually execute only once on each historical and realtime bar, at the bar close. Consequently, during a realtime bar, the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable holds the previous bar’s closing price. However, if a script sets the calc_on_every_tick parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement to true, the strategy executes with each price change of the realtime bar, like indicators do. As a result, [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) holds the latest realtime price update.

To reference the closing price of the previous bar, use close[1]. Learn more about using square brackets to reference previous values in the [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) section.

## Why declare variables with the ​var​ keyword?

The [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword is useful for storing data across multiple bars. By default, the value assigned to a variable is reset and calculated again on each new bar. This process is called [rollback](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md).

If a script declares a variable with the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword, this persistent variable is initialized only once. Variables declared in the [global scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md) are initialized on the first bar. Variables declared in a local block are initialized the first time that the local block executes. After its initial assignment, a persistent variable maintains its last value on subsequent bars until it is reassigned a new value.

In the example below, we demonstrate how to accumulate volume across bars, comparing an ordinary and a persistent “float” variable.

```
//@version=6
indicator("Var keyword example")

// Declare and initialize a persistent variable by using `var`.
var float a = 0
// Declare and initialize a normal float variable.
float b = 0

// Reset the values of a and b whenever a new day begins.
if timeframe.change("D")
    a := 0
    b := 0

// Add the current volume to both a and b.
a += volume
b += volume

// Plot the values of `a` and `b`. The value of `a` accumulates over time; `b` is reinitialized at every bar.
plot(a, "a", close > open ? #089981 : #f23645, style = plot.style_columns)
plot(b, "b", color.yellow)
```
