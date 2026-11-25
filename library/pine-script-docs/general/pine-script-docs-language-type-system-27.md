---
title: "Type system: Reference types (cont. 20)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Reference types (cont. 20)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-28.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Reference types (cont. 20).

## Reference types (cont. 20)

Where:
- [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) is the optional keyword for exporting the UDT from a library, enabling its use in other scripts. See the [User-defined types and objects](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) section of the [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) page to learn more.
- UDT_identifier is the name of the user-defined type.
- [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) is an optional keyword that enables the field’s assigned data to persist across all ticks within a bar, similar to a [varip variable](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md).
- field_type is a type keyword or identifier, which specifies the field’s type.
- field_name is the name of the field.
- value is an optional default value for the field. Each time that the script creates a new instance of the UDT, it initializes the field with the specified value. If not specified, the field’s default value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), or false if the field’s type is “bool”. Note that the default value cannot be the result of a function call or any other expression; only a literal value or a compatible built-in variable is allowed.

The following example declares a UDT named pivotPoint. The type contains two fields for storing pivot data: pivotTime and priceLevel. The pivotTime field is of the type “int”, and priceLevel is of the type “float”:

```
//@type             A custom type for creating objects that store pivot information.
//@field pivotTime  Stores the pivot's timestamp.
//@field priceLevel Stores the pivot's price.
type pivotPoint
    int   pivotTime
    float priceLevel
```

## Reference types (cont. 21)

User-defined types can contain fields for referencing other UDT objects. Additionally, UDTs support type recursion, meaning a UDT can include fields for referencing objects of the same UDT. Below, we added a nextPivot field to our pivotPoint type. Objects of this version of the UDT can store a reference (ID) to a separate object of the same pivotPoint type in this field:

```
//@type             A custom type for creating objects that store pivot information.
//@field pivotTime  Stores the pivot's timestamp.
//@field priceLevel Stores the pivot's price.
//@field nextPivot  Stores the reference to *another* instance of the `pivotPoint` type.
type pivotPoint
    int        pivotTime
    float      priceLevel
    pivotPoint nextPivot
```

Every user-defined type includes built-in *.new() and *.copy() functions for creating objects or copying existing ones. Both functions construct a new object on every call and return that object’s ID. For example, pivotPoint.new() creates a new instance of our pivotPoint type and returns its ID for use in other parts of the script.

To learn more about objects of UDTs and how to use them, see the [Objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) page.
