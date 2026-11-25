---
title: "Matrices"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/matrices
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Matrices."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-matrices-2.md
---

# Matrices

> Source: https://www.tradingview.com/pine-script-docs/language/matrices · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Matrices.

TipThis page contains advanced material. If you’re new to Pine Script®, start by learning about core language components – such as the [type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [the basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) of the [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) – and explore other, more accessible features before venturing further.

## Introduction

Pine Script matrices are [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) that store values or references in a rectangular format. They are the equivalent of two-dimensional [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) with functions and methods for inspection, modification, and advanced calculations. As with arrays, all elements within a matrix must be of the same [built-in type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), or [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

Matrices store elements using two separate indices. One index specifies which row contains the element, and the other specifies the element’s column. Both indices start at 0 and extend to one less than the total number of rows/columns in the matrix. Matrices in Pine can have dynamic numbers of rows and columns that vary across bars. The total number of elements within a matrix is the product of the number of rows and columns it contains (e.g., a five-row, five-column matrix contains 25 elements). Similar to [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md), the total number of elements in a matrix cannot exceed 100,000.

NoteWe often use the format “MxN matrix” as a shorthand for “M-row, N-column matrix”. For example, the phrase “5x5 matrix” refers to a matrix with five rows and five columns.

## Declaring a matrix

Pine Script uses the following syntax for matrix declarations:

```

[var/varip ][matrix<type> ]<identifier> = <expression>
```

Where <type> is a type template that defines the type of elements that the matrix can contain, and <expression> is an expression that returns either the reference (ID) of a matrix or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). See the [Collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn about type templates.

When initializing a matrix variable using [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), programmers must prefix the variable declaration with the [matrix](https://www.tradingview.com/pine-script-reference/v6/#type_matrix) keyword followed by a type template to explicitly define the variable’s type identifier (e.g., matrix<int> for a variable that can reference a matrix of “int” values).

The following line of code declares a myMatrix variable with an initial reference of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). It uses matrix<float> as the type identifier, telling the compiler that the variable can accept the ID of a matrix containing “float” elements:

```
matrix<float> myMatrix = na
```

If a matrix variable is not initialized with [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), specifying a type identifier is optional, because the compiler can automatically determine the variable’s accepted type from the assigned matrix ID.

This code line declares a myMatrix variable to store the result of a call to matrix.new<float>(). The call creates a two-row, two-column “float” matrix with all initial elements set to 0, and then returns the ID of that matrix. An explicit type identifier is optional in this variable declaration, because the compiler uses the assigned ID to determine that the variable’s type is matrix<float>:

## Declaring a matrix (cont. 1)

```
myMatrix = matrix.new<float>(2, 2, 0.0)
```
