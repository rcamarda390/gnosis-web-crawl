---
title: "Libraries: User-defined types and objects"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/libraries
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Libraries: User-defined types and objects."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries-5.md
---

# Libraries

> Source: https://www.tradingview.com/pine-script-docs/concepts/libraries · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Libraries: User-defined types and objects.

## User-defined types and objects

Libraries can export [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and library functions can return the references (IDs) to [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of these types.

To export a UDT, prefix its definition with the [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) keyword, similar to exporting a function:

```
//@version=6
library("Point")

export type point
    int x
    float y
    bool isHi
    bool wasBreached = false
```

Another script can import this library to create [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of the point UDT. For example, the following script imports the hypothetical “Point” library published by the userName user, then uses the point.new() function to create a new point instance on each bar:

```
//@version=6
indicator("")
import userName/Point/1 as pt
pt.point newPoint = pt.point.new()
```

Note that:
- This example does not compile, because there is no “Point” library published by a userName user. This example simply demonstrates how another script might use the hypothetical library.
- This example script uses the alias pt in the [import](https://www.tradingview.com/pine-script-reference/v6/#kw_import) statement. It then uses this alias as the namespace to access the point.new() function and the point type from our “Point” library.
- The script uses pt.point as the type keyword for the newPoint variable declaration. Using this keyword is optional, because newPoint has a defined reference. However, declaring the type explicitly using this keyword is required if we change the variable’s initial reference to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

## User-defined types and objects (cont. 1)

A library is required to export a UDT if any exported functions or methods accept or return references of that type or the IDs of [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that store references of the type. Likewise, a library must export a UDT if at least one field of another exported UDT uses the type.

By contrast, if a library uses objects of a UDT only for internal calculations, it does not need to export the type. For example, the following library uses the custom point type in its only exported function (drawPivots()). However, that function does not have a parameter of the point type, and it does not return a reference to any object of the type. Therefore, the point type does not require the [export](https://www.tradingview.com/pine-script-reference/v6/#kw_export) keyword in its declaration:
