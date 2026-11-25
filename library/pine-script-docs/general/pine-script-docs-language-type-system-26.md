---
title: "Type system: Reference types (cont. 18)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Reference types (cont. 18)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-27.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Reference types (cont. 18).

## Reference types (cont. 18)

Scripts can construct collections and type templates for most available types, including:
- All [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md): [int](https://www.tradingview.com/pine-script-reference/v6/#type_int), [float](https://www.tradingview.com/pine-script-reference/v6/#type_float), [bool](https://www.tradingview.com/pine-script-reference/v6/#type_bool), [color](https://www.tradingview.com/pine-script-reference/v6/#type_color), [string](https://www.tradingview.com/pine-script-reference/v6/#type_string), and [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- The following special types: [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [linefill](https://www.tradingview.com/pine-script-reference/v6/#type_linefill), [box](https://www.tradingview.com/pine-script-reference/v6/#type_box), [polyline](https://www.tradingview.com/pine-script-reference/v6/#type_polyline), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), [table](https://www.tradingview.com/pine-script-reference/v6/#type_table), [chart.point](https://www.tradingview.com/pine-script-reference/v6/#type_chart.point), [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint), and [volume_row](https://www.tradingview.com/pine-script-reference/v6/#type_volume_row).
- [User-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

Note that maps can use any of these types as value elements, but they can store only value types as keys. See the [Maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) page to learn more.

Collections cannot store elements of any of the following types:
- The unique types for specific built-ins, such as “plot_style”, “plot_display”, and “barmerge_gaps”.
- The “plot” or “hline” type.
- Any collection type.

## Reference types (cont. 19)

TipAlthough collections cannot directly store the IDs of other collections, they can store references to user-defined type instances that contain collection IDs in their fields. See the next section to learn more about UDTs.

#### User-defined types

The [type](https://www.tradingview.com/pine-script-reference/v6/#kw_type) keyword enables the creation of user-defined types (UDTs). UDTs are composite types; they can contain an arbitrary number of fields that can be of any supported type, including [collection types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and other user-defined types. Scripts use UDTs to create [custom objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) that can store multiple types of data in a single location.

The syntax to declare a user-defined type is as follows:

```

[export ]type <UDT_identifier>

    [varip ][field_type ]<field_name>[ = <value>]

    ...
```
