---
title: "Type system: void"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: void."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-29.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: void.

## void

Pine Script includes some [built-in functions](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) that produce side effects – such as creating triggers for [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), generating chart [visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), or modifying [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) – without returning any value or reference. The return type of these functions is “void”, which represents the absence of usable data. The “void” type applies to every function that performs actions without returning anything that the script can use elsewhere in the code.

For example, [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) performs an action (plots shapes on the chart), but it does not return a usable ID like the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function does. Therefore, its return type is “void”. Another example is the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function. The function creates an alert trigger without returning any data that the script can use elsewhere, so it also has the “void” return type.

Because “void” represents the absence of usable data, scripts cannot call functions that return “void” in other calculations or assign their results to variables. Additionally, there is no available keyword to specify that an expression returns the “void” type.

## ​na​ value

Pine Script includes a special value called [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), which is an abbreviation for “not available”. Scripts use [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) to represent an undefined value or reference. It is similar to null in Java or NONE in Python.

Pine can automatically cast [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values to almost any type. The type assigned to an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value depends on how the code uses it. However, in some cases, more than one type might be valid for a piece of code that includes [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), and the compiler cannot determine which type to assign in those cases.

For example, this line of code declares a myVar variable with an initial value of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). This line causes a compilation error, because the type of data the variable might hold later is uncertain. It might store a “float” value for plotting, a “string” value for setting text in a label, or maybe even a reference to a [drawing object](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md):

```
// This declaration causes an error, because the type that `myVar` accepts is *uncertain*.
myVar = na
```

To resolve this error, we must explicitly define the variable’s type in the code. For instance, if the myVar variable will store “float” values, we can prefix the variable with the [float](https://www.tradingview.com/pine-script-reference/v6/#type_float) keyword to specify its type as “float”:

```
// It is clear to the compiler that this variable accepts "float" values, so this declaration does not cause an error.
float myVar = na
```
