---
title: "Type system"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-2.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system.

## Introduction

Pine Script® uses a system of types and type qualifiers to categorize the data in a script and indicate where and how the script can use it. This system applies to all values and references in a script, and to the variables, function parameters, and fields that store them.

[Types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in Pine Script indicate the kinds of information that a script’s data represents. Some types directly represent values, such as numbers, logical conditions, colors, or text, while others define structures for special tasks, such as displaying [visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md) on the chart. [Qualifiers](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) indicate when the values of any given type are accessible, and whether those values can change across script executions.

The combination of a type and a qualifier forms a qualified type, which determines the operations and functions with which a value or reference is compatible.

NoteFor the sake of brevity, we often use the term “type” when referring to a qualified type.

The type system closely connects to the [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and its [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) structure – together, they determine how a script behaves as it runs on a dataset. Although it’s possible to write simple scripts without understanding these foundational topics, learning about them and their nuances is key to mastering Pine Script.

## Qualifiers

Pine’s type qualifiers ([const](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [input](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [simple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and [series](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)) indicate when values in a script are accessible – either at compile time, input time, or runtime – and whether those values can change across script executions:

"const"

Established at compile time, when the user saves the script in the Pine Editor or applies the script to a dataset. Values qualified as “const” remain constant during every script execution.

"input"

Established at input time, when the system confirms input data from the script’s “Settings/Inputs” tab or the chart. Similar to “const” values, “input” values do not change as the script runs on the dataset.

"simple"

Established by the script at runtime, on the first available bar. On all subsequent bars, values qualified as “simple” do not change.

"series"

Dynamic. Values qualified as “series” are available at runtime, and they are the only values that can change across bars.

NoteThe “const”, “input”, and “simple” qualifiers apply exclusively to [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Pine’s [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), such as [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) and [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) types, automatically inherit the “series” qualifier.

Pine Script uses the following qualifier hierarchy to determine the compatibility of values in a script’s calculations:

```

const < input < simple < series
```

In this hierarchy, “const” is the lowest (weakest) qualifier, and “series” is the highest (strongest). Any variable, parameter, or operation that accepts a value with a specific qualifier also allows a value of the same type with a weaker qualifier, but not one that is stronger.
