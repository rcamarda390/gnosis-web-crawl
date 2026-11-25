---
title: "Variable declarations: Qualifier keywords (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Qualifier keywords (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-17.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Qualifier keywords (cont. 6).

## Qualifier keywords (cont. 6)

For example, the script version below uses the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword for the INPUT_TITLE declaration. This change causes an error in the [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int) call. The [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword sets the INPUT_TITLE variable’s type to “simple string”, but the title parameter of the [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int) function requires an argument of the type “const string”. The parameter cannot accept “string” arguments with any other type qualifier:

```
//@version=6
indicator("Invalid argument qualifier demo", overlay = true)

// The `simple` keyword explicitly sets the variable's qualifier to "simple".
simple string INPUT_TITLE = "Length"

// The `input.int()` call causes a compilation error. The `title` parameter requires a "const" argument. It cannot
// accept an argument with a stronger qualifier such as "simple".
int lengthInput = input.int(10, title = INPUT_TITLE, minval = 1)

int lengthVal = chart.is_standard ? lengthInput : 1
float rma = ta.rma(close, length = lengthVal)
color plotColor = color.gray

if ta.change(rma) > 0
    plotColor := color.green
else
    plotColor := color.red

// Plot the `rma` series.
plot(rma, "RMA", plotColor, 3)
```

## Variable reassignment

In Pine Script, most variables declared by a script are mutable, meaning that the script can change (reassign) their assigned values or references (IDs) after their declarations. The only exception is for variables that a script declares using the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword, because that keyword explicitly prevents the script from reassigning those variables.

Scripts can reassign custom variables of most available [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) by using the [reassignment operator (:=)](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). The operator directly replaces the variable’s assigned value or reference with the one returned by the specified expression or structure.

For example, the following script declares a variable named myVar with an initial value of 0. Then, it uses the [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operator to reassign the variable a value of 10 and plots the result. The script plots a consistent value of 10, not 0, because the [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operation overwrites the variable’s initial value:

```
//@version=6
indicator("Variable reassignment demo")

//@variable Stores an initial value of 0.
int myVar = 0

// This operation changes the variable's value to 10. The previous value of 0 is no longer stored by the variable.
myVar := 10

// This call plots a consistent value of 10, not 0.
plot(myVar, "Plotted value", color.teal, 4)
```

Note that scripts cannot reassign variables before declaring those variables. Similarly, they cannot reassign local variables while executing code in an outer scope or a separate local scope. See the [Scopes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section below for more information.
