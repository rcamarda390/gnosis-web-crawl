---
title: "Conditional structures: ​switch​ with an expression"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/conditional-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Conditional structures: ​switch​ with an expression."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-6.md
---

# Conditional structures

> Source: https://www.tradingview.com/pine-script-docs/language/conditional-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Conditional structures: ​switch​ with an expression.

## ​switch​ with an expression

Let's look at an example of a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) using an expression:

```
//@version=6
indicator("Switch using an expression", "", true)

string maType = input.string("EMA", "MA type", options = ["EMA", "SMA", "RMA", "WMA"])
int maLength = input.int(10, "MA length", minval = 2)

float ma = switch maType
    "EMA" => ta.ema(close, maLength)
    "SMA" => ta.sma(close, maLength)
    "RMA" => ta.rma(close, maLength)
    "WMA" => ta.wma(close, maLength)
    =>
        runtime.error("No matching MA type found.")
        float(na)

plot(ma)
```

Note that:
- The expression we are switching on is the variable maType, which is of “input int” type (see here for an explanation of what the “[input](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)” qualifier is). Since it cannot change during the execution of the script, this guarantees that whichever MA type the user selects will be executing on each bar, which is a requirement for functions like [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dema) which require a “simple int” argument for their length parameter.
- If no matching value is found for maType, the [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) executes the last local block introduced by =>, which acts as a catch-all. We generate a runtime error in that block. We also end it with float(na) so the local block returns a value whose type is compatible with that of the other local blocks in the structure, to avoid a compilation error.

## ​switch​ without an expression

This is an example of a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure which does not use an expression:

```
//@version=6
strategy("Switch without an expression", "", true)

bool longCondition  = ta.crossover( ta.sma(close, 14), ta.sma(close, 28))
bool shortCondition = ta.crossunder(ta.sma(close, 14), ta.sma(close, 28))

switch
    longCondition  => strategy.entry("Long ID", strategy.long)
    shortCondition => strategy.entry("Short ID", strategy.short)
```

Note that:
- We are using the [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) to select the appropriate strategy order to emit, depending on whether the longCondition or shortCondition “bool” variables are true.
- The building conditions of longCondition and shortCondition are exclusive. While they can both be false simultaneously, they cannot be true at the same time. The fact that only one local block of the [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure is ever executed is thus not an issue for us.
- We evaluate the calls to [ta.crossover()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dcrossover) and [ta.crossunder()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dcrossunder) prior to entry in the [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure. Not doing so, as in the following example, would prevent the functions being executed on each bar, which would result in a compiler warning and erratic behavior:

```
//@version=6
strategy("Switch without an expression", "", true)

switch
    // Compiler warning! Will not calculate correctly!
    ta.crossover( ta.sma(close, 14), ta.sma(close, 28)) => strategy.entry("Long ID", strategy.long)
    ta.crossunder(ta.sma(close, 14), ta.sma(close, 28)) => strategy.entry("Short ID", strategy.short)
```
