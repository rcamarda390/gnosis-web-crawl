---
title: "Variable declarations: ​var​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: ​var​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-28.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: ​var​.

## ​var​

A variable declaration that includes the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword creates a variable that persists across bars. The variable remains initialized after the first execution of its [scope](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) on a bar’s closing tick. From that bar onward, the variable automatically preserves its assigned value or reference until the script explicitly [reassigns](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) it.

In the following example, we modified the first example from the [Default](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section above by adding the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to the count variable declaration. With this change, the script no longer reinitializes the variable on every bar. Instead, the variable becomes permanently initialized as of the closing tick of the dataset’s first bar. On each subsequent bar, the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operation increases the variable’s value by one, and that new value persists into the next execution. The script now plots a value that changes to 1 on the first bar, then to 2 on the second, and so on:

```
//@version=6
indicator("Persistence across bars demo")

//@variable A persistent variable initialized to 0 on the first bar, and then modified on each bar.
//          The script does not reinitialize this variable after the first bar.
var int count = 0

// Increment the `count` variable by one. Because the `count` variable persists, it preserves the result of this
// operation on the close of each bar. Therefore, on each bar, the variable's current value is one greater than the
// value on the previous bar.
count += 1

// Plot the variable's final value.
plot(count, "Bar counter", color.teal, 3)
```

## ​var​ (cont. 1)

Scripts can use the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword to declare persistent variables of most available [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), including [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). If a variable declared with [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) stores the reference (ID) of an object, such as a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), changes to that object’s saved data also persist across bars.

For example, the script below declares a variable named myArray using [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) and initializes it with the ID of an empty [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) created from a call to array.new<float>(). Then, it uses the variable in a call to [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) to add a new element to the array once every five bars, and plots the array’s size on the chart. The plotted size increases by one on every fifth bar without resetting to zero, because assigning an array’s ID to a [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) variable causes that array to persist while the variable continues to reference it:

```
//@version=6
indicator("Persistent collection demo")

//@variable A persistent variable that stores the ID of an array created on the first bar.
var array<float> myArray = array.new<float>()

// Push the current `close` value into the end of the array once every five bars.
if bar_index % 5 == 0
    array.push(myArray, close)

// Plot the size of the array referenced by `myArray`.
plot(array.size(myArray), "Persistent array's size", linewidth = 3)
```

Note
