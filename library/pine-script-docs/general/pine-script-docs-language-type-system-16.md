---
title: "Type system: Value types (cont. 9)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Value types (cont. 9)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-17.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Value types (cont. 9).

## Value types (cont. 9)

The [enum](https://www.tradingview.com/pine-script-reference/v6/#kw_enum) keyword enables the creation of an enum, otherwise known as an enumeration, enumerated type, or enum type. An enum is a unique type that contains distinct named fields. These fields represent the members (i.e., possible values) of the enum type. Programmers can use enums to maintain strict control over the values accepted by variables, parameters, conditional expressions, [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and the fields of [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) objects. Additionally, scripts can use the [input.enum()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.enum) function to create enum-based dropdown [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) in the “Settings/Inputs” tab.

The syntax to declare an enum is as follows:

```

[export ]enum <enumName>

    <field_1>[ = <title_1>]

    <field_2>[ = <title_2>]

    ...

    <field_N>[ = <title_N>]
```

## Value types (cont. 10)

Where:
- [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) is the optional keyword for exporting the enum from a library, enabling its use in other scripts. See the [Enum types](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) section of the [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) page to learn more about exporting enums.
- enumName is the name of the enum type. Scripts can use the enum’s name as the type keyword in [variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md), parameter and field declarations, and the type templates of collections.
- field_* is the name of an enum field. The field represents a named member (value) of the enumName type. Each field must have a unique name that does not match the name or title of any other member in the enum. To retrieve an enum member, use dot notation syntax on the enum’s name (e.g., enumName.field_1).
- title_* is a “const string” value representing the title of an enum member. If the enum declaration does not specify a member’s title, its title is the “string” representation of its name. The [input.enum()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.enum) function displays enum member titles within a dropdown input in the “Settings/Inputs” tab. To retrieve the “string” title of an enum member, use the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) function on that member (e.g., str.tostring(enumName.field_1)). As with member names, each enum member’s title must be unique; it cannot match the name or title of another member in the same enum.

The following code block declares an enum named maChoice. Each field within the declaration represents a unique, constant member of the maChoice enum type with a distinct title:

## Value types (cont. 11)

```
//@enum       An enumeration of named values for moving average selection.
//@field sma  Specifies a Simple Moving Average.
//@field ema  Specifies an Exponential Moving Average.
//@field wma  Specifies a Weighted Moving Average.
//@field hma  Specifies a Hull Moving Average.
enum maChoice
    sma = "Simple Moving Average"
    ema = "Exponential Moving Average"
    wma = "Weighted Moving Average"
    hma = "Hull Moving Average"
```

The following script uses the [input.enum()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.enum) function to create a dropdown input from our maChoice enum in the “Settings/Inputs” tab. The dropdown displays each field’s title as a possible choice. The value of maInput is the maChoice member corresponding to the selected title. The script compares the maChoice value inside a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure to determine which ta.*() function it uses to calculate a moving average:
