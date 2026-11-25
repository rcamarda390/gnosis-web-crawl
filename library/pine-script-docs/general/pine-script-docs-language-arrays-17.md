---
title: "Arrays: Sorting (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Sorting (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-18.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Sorting (cont. 6).

## Sorting (cont. 6)

NoteIf an “int”, “float”, or “string” array contains elements with [na values](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or empty strings (e.g., ""), an [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) call moves those elements to the end of the array if the order argument is [order.ascending](https://www.tradingview.com/pine-script-reference/v6/#const_order.ascending), or to the beginning of the array if the argument is [order.descending](https://www.tradingview.com/pine-script-reference/v6/#const_order.descending). Likewise, the array constructed by an [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort_indices) call stores the indices for [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values or empty strings as its first or last elements, depending on the order argument.

#### Sorting arrays of user-defined types

The [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) and [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort_indices) functions can also sort arrays whose elements refer to [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). For such arrays, the functions compare values from one of the “int”, “float”, or “string” fields of each object referenced by the array’s elements, using the sorting rules described in the [Sorting](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section above.

## Sorting (cont. 7)

The sort_field parameter of these functions specifies which object field they analyze to sort a UDT array’s elements. The parameter can specify a field using either a “const int” or “const string” argument:
- A “const int” argument specifies a field by its field index, where a value of 0 refers to the first field listed in the [type declaration](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), 1 refers to the second field, and so on. The value can be any non-negative, non-na number up to one less than the total number of fields.
- A “const string” argument specifies a field by its identifier (name). The string must literally match one of the field names listed in the type declaration.

The default sort_field value is 0, meaning that an [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) or [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort_indices) call attempts to compare values from the first field of each object referenced by the specified array if no argument is specified.

The following example script demonstrates the sorting behavior for arrays of UDT elements. The script declares a custom type named myType with three fields: field0, field1, and field2. On the last historical bar, it creates five myType objects, stores their IDs in an array, then executes an [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) call to sort the array in ascending order using each object’s first, second, or third field, depending on the selected [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md). The script loops through the sorted array using a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to create a custom string representation of its structure, then displays the resulting string’s text in a label:
