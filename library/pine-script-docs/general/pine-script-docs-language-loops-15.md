---
title: "Loops: ​for...in​ loops"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: ​for...in​ loops."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-16.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: ​for...in​ loops.

## ​for...in​ loops

The [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop statement creates a collection-controlled loop, which uses the contents of a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to control its iterations. This loop structure is often the preferred approach for looping through [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), and [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md).

A [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop traverses a collection in order, retrieving one of its stored items on each iteration. Therefore, the loop’s boundaries depend directly on the number of items ([array](https://www.tradingview.com/pine-script-reference/v6/#type_array) elements, [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) rows, or [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) key-value pairs).

Pine Script features two general forms of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop statement. The first form uses the following syntax:

```

[variables = | :=] for item in collection_id

    statements | continue | break

    return_expression
```

Where item is a variable that holds sequential values or references from the specified collection_id. The variable starts with the collection’s first item and takes on successive items in order after each iteration. This form is convenient when a script must access values from an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) or [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) iteratively but does not require the item’s index in its calculations.

The second form has a slightly different syntax that includes a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in its header:

## ​for...in​ loops (cont. 1)

```

[variables = | :=] for [index, item] in collection_id

    statements | continue | break

    return_expression
```

Where index is a variable that contains the index or key of the retrieved item. This form is convenient when a task requires using a collection’s items and their indices in iterative calculations. This form of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop is required when directly iterating through the contents of a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map). See [this section](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) below for more information.

Refer to the [Common characteristics](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) section above for detailed information about the variables, statements, continue, break, and return_expression parts of the loop’s syntax.

The iterative behavior of a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop depends on the type of collection the header specifies as the collection_id:
- When using an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) in the header, the loop performs [element-wise iteration](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), meaning the retrieved item on each iteration is one of the array’s elements.
- When using a [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) in the header, the loop performs [row-wise iteration](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), which means that each item represents a row array.
- When using a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) in the header, the loop performs [pair-wise iteration](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), which retrieves a key and corresponding value on each iteration.
