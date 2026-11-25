---
title: "Enums"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/enums
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Enums."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums-2.md
---

# Enums

> Source: https://www.tradingview.com/pine-script-docs/language/enums · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Enums.

TipThis page contains advanced material. If you’re new to Pine Script®, start by learning about core language components — such as the [type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [the basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) of the [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) — and explore other, more accessible features before venturing further.

## Introduction

Pine Script Enums, otherwise known as enumerations, enumerated types, or [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), are unique data types with all possible values (members) explicitly defined by the programmer in advance. They provide a human-readable, expressive way to declare distinct sets of predefined values that variables, conditional expressions, and [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) can accept, allowing more strict control over the values used in a script’s logic.

## Declaring an enum

To declare an enum, use the [enum](https://www.tradingview.com/pine-script-reference/v6/#kw_enum) keyword with the following syntax:

```

[export ]enum <enumName>

    <field_1>[ = <title_1>]

    <field_2>[ = <title_2>]

    ...

    <field_N>[ = <title_N>]
```

Each field in the enum represents a unique, named member (value) of the [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Users can specify optional “const string” titles for enum fields to add extra information about what their values represent. If the programmer does not specify a field’s title, its title is the “string” representation of its name. [Enum inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) display enum field titles within their dropdown menus in a script’s “Settings/Inputs” tab. Scripts can also retrieve enum field titles using the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) function, allowing their use in additional calculations. See [this section](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md) below for more information.

While the above syntax may look similar to the syntax for declaring [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), it’s crucial to understand that [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [UDTs](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) serve different purposes. Scripts use [UDTs](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to create [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) with “series” fields that can hold values of any specified type. In contrast, enums are distinct groups of “const” fields representing the specific, predefined values of the same unique type. Scripts can use these types to define identifiers and [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that allow only a limited set of possible values.
