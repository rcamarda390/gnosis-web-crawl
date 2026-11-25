---
title: "Variable declarations: Qualifier keywords"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Qualifier keywords."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-14.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Qualifier keywords.

## Qualifier keywords

A [single-variable declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) that includes a qualifier keyword ([const](https://www.tradingview.com/pine-script-reference/v6/#type_const), [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple), or [series](https://www.tradingview.com/pine-script-reference/v6/#type_series)) before the [type keyword](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) specifies the variable’s [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). A variable’s type qualifier indicates when the assigned value must be accessible, and whether the value can change during or across script executions. Qualifier keywords are almost always optional. The only exception is for a [library’s](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) exported variables, which require the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword in their declarations.

Below, we list how each qualifier keyword affects declared variables of [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md):

const

The variable has the [“const” qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). It accepts only a “const” value, which is a compile-time constant that never changes at runtime. Additionally, the keyword prevents the script from [reassigning](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) the variable. Other code that requires any value of the type specified by the type keyword can use the variable, because the “const” qualifier is the weakest in Pine’s [qualifier hierarchy](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

simple

## Qualifier keywords (cont. 1)

The variable has the [“simple” qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). It accepts a “simple” value, which becomes available at runtime, during script executions on the first bar of the dataset, and remains consistent across all subsequent bars. It can also accept a value with a weaker qualifier (“input” or “const”). The script can use the variable in any code that allows “simple” values of the given type, but not in any code that requires values with the “input” or “const” qualifiers.

series

The variable has the [“series” qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). It can accept values with any type qualifier, because “series” is the strongest qualifier in Pine’s qualifier hierarchy. The variable’s value is available at runtime and can change on any bar. The script can use the variable in code that allows “series” values of the given type, but not in any code that requires a value with a weaker qualifier.

NoteIt is possible to use a qualifier keyword when declaring variables of most [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). However, in such declarations, the keyword does not directly define the variable’s type qualifier. Instances of these types always have the “series” qualifier. Therefore, the variables that store their IDs automatically inherit the “series” qualifier, regardless of any qualifier keyword. See the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn more.

If the declaration of a value-type variable does not include a qualifier keyword, the compiler automatically assigns the variable the strongest type qualifier used by the expressions and structures that determine its value, including those that the script uses to [reassign](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) the variable after declaring it.
