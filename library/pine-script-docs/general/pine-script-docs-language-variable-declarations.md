---
title: "Variable declarations"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-2.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations.

## Introduction

Variables are named containers that store calculated values or other data for a script to access and use within a given scope. Variables in Pine Script® can hold data of any available [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that is not [void](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), including the direct values of [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and the IDs (references) of [drawings](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [plots](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or other instances of [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

A variable in Pine Script consists of three main parts:
- An [identifier](by-subject/pine-script-docs/general/pine-script-docs-language-identifiers.md) (name), which represents the variable in the source code.
- A [qualified type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), which determines the kind of data the variable stores and whether the data can change.
- An assigned value or reference.

Programmers write variable declarations to create custom variables for working with data of specific types when the available [built-in variables](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) do not suffice. A variable declaration is a statement specifying that, from a particular point onward in a specific scope, an identifier refers to a variable with a given initial value or reference. The script accesses the saved value or reference while evaluating expressions or statements that use the variable’s identifier.

## Introduction (cont. 1)

There are two forms of variable declarations in Pine Script:
- [Single-variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) declare and initialize one variable. Programmers can include optional keywords in the statement to define the variable’s type and its declaration behavior, or to export the variable from a [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md).
- [Tuple declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) declare and initialize multiple variables using a tuple format. Programmers use these statements to declare variables that hold the data from function calls, [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), or [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) that return [tuples](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of data.

All of the statements in the following code block are examples of valid variable declarations. Each identifier to the left of an [=](https://www.tradingview.com/pine-script-reference/v6/#op_=) operator in the code is the name of a new variable, and the expression or structure to the right determines that variable’s initial value or reference:
