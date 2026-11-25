---
title: "Enums: Collecting enum members"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/enums
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Enums: Collecting enum members."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums-6.md
---

# Enums

> Source: https://www.tradingview.com/pine-script-docs/language/enums · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Enums: Collecting enum members.

## Collecting enum members

Pine Script [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) ([arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md)) can store enum members, allowing strict control over the values they can contain. To create a collection of enum members, include the enum’s name in the type template of the *.new*() function from the collection’s namespace (e.g., [array.new<type>()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new%3Ctype%3E)).

For example, the following code block creates an empty [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) object to store members of a FooBar enum. The only values that the array can contain are FooBar.foo, FooBar.bar, FooBar.baz, and [na](https://www.tradingview.com/pine-script-reference/v6/#var_na):

```
//@variable An enumeration of miscellaneous named members.
enum FooBar
    foo
    bar
    baz

//@variable An array that can only contain the following values: `FooBar.foo`, `FooBar.bar`, `FooBar.baz`, `na`.
array<FooBar> fooBarArray = array.new<FooBar>()
```

Enums are particularly helpful when working with [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md), as unlike other non-fundamental [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), scripts can declare [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) with keys of an [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), enabling strict control over all possible keys allowed in their key-value pairs.

## Collecting enum members (cont. 1)

The following example uses a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) with enum keys and “int” values to track and count signal states across chart bars. The script’s Signal enum contains five fields representing specific named states. The signalCounters [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) uses the Signal name as the first keyword in its type template to specify that it can accept only Signal members as keys.

The script uses a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure to calculate a signalState variable whose value is a member of the Signal enum, which it uses to determine the counter value to update in the signalCounters map. It constructs a “string” to represent the key-value pairs of the [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) and displays the result in a single-cell [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) on the last chart bar:
