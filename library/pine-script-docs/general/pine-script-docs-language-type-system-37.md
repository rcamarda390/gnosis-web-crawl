---
title: "Type system: Value vs. reference types (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Value vs. reference types (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-36.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-38.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Value vs. reference types (cont. 2).

## Value vs. reference types (cont. 2)

For example, the following script declares a myLabel variable and assigns it the result of a [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) function call with constant x and y arguments on the first bar. Although the script calls [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) only once, with “const” arguments, the variable’s type is “series label”. The type is not “const label”, because every call to the function returns a new, unique [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) reference, which no other call can reproduce:

```
//@version=6
indicator("'series' reference demo")

//@variable References a label created on the first bar using "const" arguments.
//          Although the script creates only one label, using constant values, this variable's type is "series label"
//          because the assigned `label` reference is *unique*. No additional function calls can create the same label
//          instance or return the same reference.
var label myLabel = label.new(0, 0, "A new 'series' label")
```

Note that:
- The script creates a label only on the first bar because the variable that stores its reference is declared in the global scope using the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword. See the [Declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section of the [Variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) page to learn more.

## Modifying variables vs. objects

Each variable of a [value type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) holds an independent value, and the only way to modify that variable’s data is by using the reassignment or compound assignment [operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). Each use of these operators directly overwrites the stored value, thus removing it from the current execution.

Scripts can also modify variables of [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) with the [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operator, but not a compound assignment operator such as [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=), because object references are not compatible with arithmetic or logical operations. However, it’s crucial to note that reassigning a variable of a reference type does not directly affect any object; it only assigns another reference to that variable. The object referenced before the operation can remain in memory and affect the script’s results, depending on the type and the script’s logic.

To understand this distinction, consider the following script, which uses a variable to store [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) references on the last historical bar. First, the script initializes the myLabel variable with the result of one [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) call. Then, it uses the [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operator to assign the variable the result of a second [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) call. Reassigning the myLabel variable only changes the variable’s stored reference; it does not overwrite the first [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) object. The first label still exists in memory. Consequently, this script displays two separate drawings:
