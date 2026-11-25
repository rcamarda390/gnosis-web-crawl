---
title: "Type system: Using ​const​ with reference types"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Using ​const​ with reference types."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-43.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-45.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Using ​const​ with reference types.

## Using ​const​ with reference types

Scripts can use the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword when declaring variables of most [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), except for [plot](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [hline](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). However, with reference types, the keyword behaves differently than it does with [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

Recall that for a variable of a value type, the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword directly restricts the [qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) of that variable to “const”, and it prevents the script from using the reassignment or compound assignment [operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) to modify that variable – even if the assigned value from those operations is otherwise a constant.

For variables of reference types, using the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword to declare them also prevents a script from reassigning those variables. However, in contrast to its behavior with value types, the keyword does not set the qualifier of a reference-type variable to “const”. As explained in previous sections, reference types automatically inherit the “series” qualifier, because each call to a function that creates objects produces a new object with a unique reference – any call to the function in the code never returns the same object reference more than once.

## Using ​const​ with reference types (cont. 1)

For example, the script below creates an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) of pseudorandom “float” values using [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from), and then assigns the returned reference to a variable declared using the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword on each bar. During each execution, the [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from) call creates a new array and returns a unique “series” reference. However, this script does not cause an error, even though the variable’s qualifier is “series”, because the variable’s assigned reference remains consistent for the rest of each execution:

```
//@version=6
indicator("Using `const` with reference types demo")

//@variable Holds a reference to an array of three pseudorandom "float" values.
//          Although the variable is declared using `const`, the reference returned by `array.from()` has the "series"
//          qualifier, because each execution creates a new, unique array object. Additionally, all elements in the
//          array are of the type "series float".
//          This *does not* cause an error, because the script does not *reassign* the variable during any execution.
const array<float> randArray = array.from(math.random(), math.random(), math.random())

// Plot the sum of the `randArray` elements.
plot(randArray.sum())
```

However, if we use the [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operator to reassign the randArray variable, a compilation error occurs, because the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword prevents the script from assigning another array reference to the variable during each execution. For example:
