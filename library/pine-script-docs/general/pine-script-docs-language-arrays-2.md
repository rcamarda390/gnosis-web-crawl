---
title: "Arrays: Declaring arrays"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Declaring arrays."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-3.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Declaring arrays.

## Declaring arrays

Pine Script uses the following syntax for array declarations:

```

[var/varip ][array<type> ]<identifier> = <expression>
```

Where <type> is a type template that defines the type of elements that the array can contain, and <expression> is an expression that returns either the ID of an array or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). See the [Collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page to learn about type templates.

When declaring an array variable, programmers can use the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) keyword followed by a type template to explicitly define the variable’s type identifier (e.g., array<int> for a variable that can reference an array of “int” values).

NoticeIt is also possible to specify an array variable’s type by prefixing its declaration with the element type keyword, followed by empty square brackets ([]). For example, a variable whose declaration includes int[] as the type keyword accepts the type array<int>. However, this legacy format is deprecated; future versions of Pine Script might not support it. Therefore, we recommend using the array<type> format to define type identifiers for consistency.

Specifying a type identifier for a variable or function parameter that holds array references is usually optional. The only exceptions are when initializing an identifier with an [na value](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), defining exported [library functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) whose parameters accept array IDs, or declaring [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) with fields for storing array IDs. Even when not required, note that specifying an array variable’s type helps promote readability, and it helps the Pine Editor provide relevant code suggestions.

## Declaring arrays (cont. 1)

The following line of code declares an array variable named prices that has an initial reference of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). This variable declaration requires a type identifier, because the compiler cannot automatically determine the type that [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) represents:

```
array<float> prices = na
```

Scripts can use the following functions to create new arrays: [array.new<type>()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.new%3Ctype%3E), [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from), or [array.copy()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.copy). Each of these functions creates a new array and returns a non-na ID for use in other parts of the code. Note that these functions accept “series” arguments for all parameters, meaning the constructed arrays can have dynamic sizes and elements on each call.

The following example creates an empty “float” array and assigns its ID to a prices variable. Specifying a type identifier for the prices variable is not required in this case, because the variable automatically inherits the function’s returned type (array<float>):

```
prices = array.new<float>(0)
```

Note
