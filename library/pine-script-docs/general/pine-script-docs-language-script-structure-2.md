---
title: "Script structure: Code"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/script-structure
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Script structure: Code."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-script-structure-3.md
---

# Script structure

> Source: https://www.tradingview.com/pine-script-docs/language/script-structure · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Script structure: Code.

## Code

Lines in a script that are not [comments](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) or [compiler annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) are statements, which implement the script's algorithm. A statement can be one of these:
- [variable declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md)
- [variable reassignment](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md)
- [function definition](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md)
- [built-in function call](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md), [user-defined function call](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) or [a library function call](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md)
- [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if), [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for), [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while), [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch), [type](https://www.tradingview.com/pine-script-reference/v6/#kw_type), or [enum](https://www.tradingview.com/pine-script-reference/v6/#kw_enum) structure.

## Code (cont. 1)

Statements can be arranged in multiple ways:
- Some statements can be expressed in one line, like most variable declarations, lines containing only a function call or single-line function declarations. Lines can also be [wrapped](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) (continued on multiple lines). Multiple one-line statements can be concatenated on a single line by using the comma as a separator.
- Others statements such as structures or multiline function definitions always require multiple lines because they require a local block. A local block must be indented by a tab or four spaces. Each local block defines a distinct local scope.
- Statements in the global scope of the script (i.e., which are not part of local blocks) cannot begin with white space (a space or a tab). Their first character must also be the line's first character. Lines beginning in a line's first position become by definition part of the script's global scope.

A simple valid Pine Script indicator can be generated in the Pine Script Editor by using the “Open” button and choosing “New blank indicator”:

```
//@version=6
indicator("My Script")
plot(close)
```

This indicator includes three local blocks, one in the barIsUp() function declaration, and two in the variable declaration using an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure:

```
//@version=6

indicator("", "", true)    // Declaration statement (global scope)

barIsUp() =>    // Function declaration (global scope)
    close > open    // Local block (local scope)

plotColor = if barIsUp()  // Variable declaration (global scope)
    color.green     // Local block (local scope)
else
    color.red       // Local block (local scope)

bgcolor(color.new(plotColor, 70))   // Call to a built-in function  (global scope)
```

You can bring up a simple Pine Script strategy by selecting “New blank strategy” instead:

## Code (cont. 2)

```
//@version=6
strategy("My Strategy", overlay=true, margin_long=100, margin_short=100)

longCondition = ta.crossover(ta.sma(close, 14), ta.sma(close, 28))
if (longCondition)
    strategy.entry("My Long Entry Id", strategy.long)

shortCondition = ta.crossunder(ta.sma(close, 14), ta.sma(close, 28))
if (shortCondition)
    strategy.entry("My Short Entry Id", strategy.short)
```

## Comments

Double slashes (//) define comments in Pine Script. Comments can begin anywhere on the line. They can also follow Pine Script code on the same line:

```
//@version=6
indicator("")
// This line is a comment
a = close // This is also a comment
plot(a)
```

The Pine Editor has a keyboard shortcut to comment/uncomment lines: ctrl + /. You can use it on multiple lines by highlighting them first.
