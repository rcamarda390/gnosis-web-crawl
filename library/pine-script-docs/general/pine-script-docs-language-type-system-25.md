---
title: "Type system: Reference types (cont. 16)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Reference types (cont. 16)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-26.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Reference types (cont. 16).

## Reference types (cont. 16)

Below, we list some examples of collection type identifiers and the types that they represent:
- array<int> – an array type for storing “int” values.
- array<label> – an array type for storing [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) IDs.
- array<myUDT> – an array type for storing references to objects of a myUDT [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- matrix<float> – a matrix type for storing “float” values.
- matrix<line> – a matrix type for storing [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) IDs.
- map<string, float> – a map type for storing key-value pairs with “string” keys and “float” value elements.
- map<int, myUDT> – a map type for storing “int” values as keys, and references to myUDT objects as value elements.

Scripts also use type templates in the *.new*() functions that create new collections. For example, a call to array.new<int>() creates an array that stores “int” values, and a call to map.new<int, color>() creates a map that stores “int” keys and corresponding “color” values.

Programmers can explicitly define variables, parameters, and fields that accept references to objects of specific collection types by using the type identifier as the type keyword in the declaration. The following code snippet declares variables that hold references to collections of the type array<int>, array<float>, and matrix<float>:

```
//@variable References an "int" array with a single element.
array<int> myIntArray = array.new<int>(1, 10)

//@variable Holds an initial reference of `na`. Can reference an array of "float" values.
array<float> myFloatArray = na

//@variable References a "float" matrix with two rows and three columns.
matrix<float> myFloatMatrix = matrix.new<float>(2, 3, 0.0)
```

Notice

## Reference types (cont. 17)

The array namespace also includes legacy functions for creating arrays of specific built-in types. For example, [array.new_float()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new_float) creates a “float” array, just like array.new<float>(). However, we recommend using the general-purpose [array.new<type>()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new%3Ctype%3E) function, because it can create arrays of any supported type.

An alternative way to specify an array variable’s type is to prefix its declaration with the element type keyword, followed by empty square brackets ([]). For example, a variable whose declaration includes int[] as the type keyword accepts a reference to a collection of the type array<int>. However, this legacy format is deprecated; future versions of Pine Script might not support it. Therefore, we recommend using the array<type> format to define type identifiers for readability and consistency.

Note that there are no alternative *.new*() functions or type declaration formats for matrices or maps.
