---
title: "Type system: Value vs. reference types"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Value vs. reference types."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-35.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-37.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Value vs. reference types.

## Value vs. reference types

TipThis section contains advanced details about the differences between value and reference types. To make the most of this information, we recommend that newcomers to Pine Script start by reading about the available [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and then come back to this section to learn more about their differences.

Every type in Pine Script, excluding [void](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), is either a [value type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or a [reference type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

All [fundamental types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and the unique types for specific function parameters are value types. These types directly represent values, which scripts can use in arithmetic, comparison, or logical [operations](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). Variables of these types store values. Likewise, expressions that return these types return values. Values can become available at compile time, input time, or runtime. Therefore, they can inherit any [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), depending on their use in the code.

## Value vs. reference types (cont. 1)

By contrast, [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and special types – including [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill), [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), and [collection types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) – are reference types. These types serve as structures for creating objects. An object is not a value; it is a logical entity that stores data in a distinct memory location. Each separate object has a unique associated reference, similar to a pointer, which identifies the object in memory and enables the script to access its data. Variables of reference types hold these object references; they do not store objects directly.

NoteFor simplicity and ease of discussion, we sometimes use the term “ID” as a substitute for “object reference”.

Scripts create objects exclusively at runtime, using the available constructor functions from the type’s namespace (e.g., [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new)). Every call to these functions creates a new object with a unique reference. Therefore, unlike value types, reference types automatically inherit the “series” qualifier; they never inherit weaker qualifiers such as “simple” or “const”.
