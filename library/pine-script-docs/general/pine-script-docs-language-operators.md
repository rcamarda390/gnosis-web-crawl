---
title: "Operators"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Operators."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-2.md
---

# Operators

> Source: https://www.tradingview.com/pine-script-docs/language/operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Operators.

## Introduction

Some operators are used to build expressions returning a result:
- Arithmetic operators
- Comparison operators
- Logical operators
- The [?:](https://www.tradingview.com/pine-script-reference/v6/#op_%7Bquestion%7D%7Bcolon%7D) ternary operator
- The [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) history-referencing operator

Other operators are used to assign values to variables:
- = is used to assign a value to a variable, but only when you declare the variable (the first time you use it)
- := is used to assign a value to a previously declared variable. The following operators can also be used in such a way: +=, -=, *=, /=, %=

As is explained in the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page, qualifiers and types play a critical role in determining the type of results that expressions yield. This, in turn, has an impact on how and with what functions you will be allowed to use those results. Expressions always return a value with the strongest qualifier used in the expression, e.g., if you multiply an “input int” with a “series int”, the expression will produce a “series int” result, which you will not be able to use as the argument to length in [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dema).

This script will produce a compilation error:

```
//@version=6
indicator("")
lenInput = input.int(14, "Length")
factor = year > 2020 ? 3 : 1
adjustedLength = lenInput * factor
ma = ta.ema(close, adjustedLength)  // Compilation error!
plot(ma)
```

## Introduction (cont. 1)

The compiler will complain: Cannot call 'ta.ema' with argument 'length'='adjustedLength'. An argument of 'series int' type was used but a 'simple int' is expected;. This is happening because lenInput is an “input int” but factor is a “series int” (it can only be determined by looking at the value of [year](https://www.tradingview.com/pine-script-reference/v6/#var_year) on each bar). The adjustedLength variable is thus assigned a “series int” value. Our problem is that the Reference Manual entry for [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dema) tells us that its length parameter requires a “simple” value, which is a weaker qualifier than “series”, so a “series int” value is not allowed.

The solution to our conundrum requires:
- Using another moving average function that supports a “series int” length, such as [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dsma), or
- Not using a calculation producing a “series int” value for our length.
