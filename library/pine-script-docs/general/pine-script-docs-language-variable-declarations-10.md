---
title: "Variable declarations: Declaring qualified types"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Declaring qualified types."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-11.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Declaring qualified types.

## Declaring qualified types

Every variable has an assigned [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and a [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), which together define the variable’s qualified type. A variable’s type determines what kind of data the variable represents in the script’s calculations, as well as the types of data that the script can pass to the variable. A variable’s qualifier indicates when the assigned data is available and whether it can change across executions.

TipProgrammers can inspect a variable’s qualified type by hovering over its identifier in the Pine Editor. The editor displays a pop-up window that shows the variable’s type information below its defined description.

By default, the Pine Script compiler automatically determines the qualified type of a variable based on its assigned data. However, in [single-variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), programmers can override this behavior and specify qualified types directly by prefixing the declared identifiers with [type keywords](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) and [qualifier keywords](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md).

The following sections explain how these keywords affect declared variables. For detailed information about Pine’s types and qualifiers, and how they work, refer to the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page.

## Declaring qualified types (cont. 1)

Note[Tuple declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) do not support extra keywords for specifying qualified types. As such, each variable from a tuple declaration automatically inherits the same type as its assigned value or reference, and all the variables inherit the strongest type qualifier used by the function call or structure. See the [Tuples](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn more.

## Type keywords

A variable declaration that prefixes the variable’s identifier with a type keyword specifies the [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of data that the variable represents in the script’s calculations.
