---
title: "Matrices: Sorting (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices: Sorting (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-23.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices: Sorting (cont. 7).

## Sorting (cont. 7)

TipTo release the original matrix from memory after creating a copy with sorted columns, [reassign](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) the copy’s ID to the variable or field that stores the ID of the original matrix.

#### Sorting matrices of user-defined types

The [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) function can also sort matrices whose elements reference [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). For such matrices, the function compares values from one of the “int”, “float”, or “string” fields of each object referenced by the elements in a specified column, using the sorting rules described in the [Sorting](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) section above.

The function’s sort_field parameter specifies which object field a call to the function uses to sort the rows in the matrix. The parameter can specify a field using either a “const int” or “const string” argument:
- A “const int” argument specifies a field by its field index, where a value of 0 refers to the first field listed in the [type declaration](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), 1 refers to the second field, and so on. The value can be any non-negative number up to one less than the total number of fields.
- A “const string” argument specifies a field by its identifier (name). The string must literally match one of the field names listed in the type declaration.

The default sort_field argument is 0. Therefore, if a [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) call does not specify a sort_field argument, it attempts to sort rows in the matrix by comparing the first field of each object referenced by a given column.

## Sorting (cont. 8)

The following script is a modified form of the first example in the [Sorting arrays of user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) section of the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) page. It sorts a 3x2 matrix of object IDs instead of an array of IDs. The script declares a custom type named myType with three fields: field0, field1, and field2. Then, it creates six myType objects and stores their IDs in a matrix on the last historical bar. The script executes a [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) call to sort the rows of the matrix by the first, second, or third field of the objects referenced on a given column, depending on the selected [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md). The script loops through the matrix with a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to create a concatenated string representing its sorted structure, then displays the resulting string’s text in a label:
