---
title: "Data structures: Can I use matrices or multidimensional arrays in Pine Script?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: Can I use matrices or multidimensional arrays in Pine Script?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-20.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: Can I use matrices or multidimensional arrays in Pine Script?.

## Can I use matrices or multidimensional arrays in Pine Script?

Pine Script does not directly support multidimensional arrays; however, it provides [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) and [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) (UDTs). Programmers can use these data structures to create and manipulate complex datasets.

Matrices

Pine Script [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) are like two-dimensional arrays. They organize data in a rectangular grid, facilitating operations like transformations, linear algebra, and other complex calculations. They are particularly useful for quantitative modeling, such as portfolio optimization, correlation matrix analysis, and more. Just as in [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), all elements in a matrix must be of the same [type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), which can be a built-in or a [user-defined](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) type. Pine Script provides a range of functions for [manipulating](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) and performing [calculations](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) on matrices, including addition, subtraction, multiplication, and more.

Using UDTs for multidimensional structures

Programmers can achieve similar functionality to multidimensional arrays through defining [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) (UDTs). For example, a script can define a UDT that includes an array as one of its fields. UDTs themselves can be contained in arrays. In this way, scripts can effectively have arrays of arrays.

For more information, see the sections on [Matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md), [Maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md), and [Objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) in the User Manual.

## How can I debug objects?

To debug [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md), create custom functions that break down an object into its constituent fields and convert these fields into strings. See the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the User Manual for information about methods to display debug information. In particular, [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) can display extensive and detailed debug information. See the FAQ section about debugging arrays [using Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md) for an explanation of using logs for debugging.

In our example script, we create a [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) (UDT) named openLine, which includes fields such as price, openTime, and a line object called level. On the first bar of each session, the script initializes a new openLine instance. This object tracks the session’s opening price and time, and it draws a line at the open price, extending from the session’s start to its close. An array stores each openLine object. A custom function debugOpenLine() breaks an openLine object into its individual fields, converts the fields to strings, and then logs a message that displays these strings in the console.
