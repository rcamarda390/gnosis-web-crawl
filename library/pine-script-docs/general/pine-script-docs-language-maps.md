---
title: "Maps"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/maps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Maps."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-maps-2.md
---

# Maps

> Source: https://www.tradingview.com/pine-script-docs/language/maps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Maps.

TipThis page contains advanced material. If you’re new to Pine Script®, start by learning about core language components – such as the [type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [the basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) of the [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) – and explore other, more accessible features before venturing further.

## Introduction

Pine Script maps are [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that store data in key-value pairs. They enable scripts to collect multiple values or references in a single location and associate those elements with specific unique values (keys).

In contrast to [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), maps are unordered collections. Scripts do not access a map’s value elements by traversing an internal index. Instead, they quickly access values by using the keys from the collection’s key-value pairs as lookup indices.

A map’s key elements must be of a [value type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), including any fundamental type or [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Maps do not allow the IDs of any [reference type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) as keys, but they do allow those IDs as value elements. Note that, as with other collections, maps cannot directly store the IDs of other collections. However, their value elements can store references to objects of [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that have collection-type fields. See the [Maps of other collections](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) section to learn more.

Similar to arrays and matrices, maps can contain up to 100,000 elements in total. However, because each key-value pair in a map consists of two elements (a unique key and associated value), the maximum number of key-value pairs that a map can contain is 50,000.

## Declaring a map

Pine Script uses the following syntax for map declarations:

```

[var/varip ][map<keyType, valueType> ]<identifier> = <expression>
```

Where <keyType, valueType> is the type template that defines the types of key elements and value elements that the map can contain, and <expression> is an expression that returns either the reference (ID) of a map or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). See the [Collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn about type templates.

When initializing a map variable using [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), programmers must prefix the variable declaration with the [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) keyword followed by a type template to explicitly define the variable’s type identifier (e.g., map<int, float> for a variable that can reference a map of “int” key elements and “float” value elements).

The following line of code declares a myMap variable with an initial reference of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). The variable declaration includes the type identifier map<string, float>, which tells the compiler that the variable can accept the ID of a map containing “string” keys and corresponding “float” values:

```
map<string, float> myMap = na
```

If a map variable is not initialized with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), specifying the type identifier is optional, because the compiler can automatically determine the variable’s accepted type from the assigned map ID.

## Declaring a map (cont. 1)

For example, the following line calls map.new<string, float>() to create an empty map that stores “string” keys and “float” values, then assigns the resulting ID to the myMap variable. An explicit type identifier is optional in this variable declaration, because the compiler uses the assigned ID to determine that the variable’s type is map<string, float>:

```
myMap = map.new<string, float>()
```
