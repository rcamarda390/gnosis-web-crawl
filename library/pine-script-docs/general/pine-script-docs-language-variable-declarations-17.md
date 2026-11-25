---
title: "Variable declarations: Variable reassignment (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Variable reassignment (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-18.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Variable reassignment (cont. 1).

## Variable reassignment (cont. 1)

For example, a compilation error occurs if we move the [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operation above the myVar declaration in the previous script, because the variable is not available at that point in the global scope:

```
//@version=6
indicator("Invalid reassignment of undeclared variable demo")

// This operation causes a compilation error.
// The `myVar` identifier does not refer to a valid variable in this part of the code.
myVar := 10

// The reassignment operation must occur *after* this declaration.
int myVar = 0

plot(myVar, "Plotted value", color.teal, 4)
```

Scripts can also reassign variables of specific [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) by using the [compound assignment](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) operators. These operators perform an arithmetic operation using the value of a variable and another specified value, and then reassign the result directly to the original variable:
- Addition/concatenation assignment ([+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=))
- Subtraction assignment ([-=](https://www.tradingview.com/pine-script-reference/v6/#op_-=))
- Multiplication assignment ([*=](https://www.tradingview.com/pine-script-reference/v6/#op_*=))
- Division assignment ([/=](https://www.tradingview.com/pine-script-reference/v6/#op_/=))
- Modulo (remainder) assignment ([%=](https://www.tradingview.com/pine-script-reference/v6/#op_%25=))

## Variable reassignment (cont. 2)

NoteMost compound assignment operators are compatible with variables or fields of only the “int” and “float” types. However, the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator is also compatible with variables of the “string” type. Additionally, scripts can use the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) and [-=](https://www.tradingview.com/pine-script-reference/v6/#op_-=) operators to modify variables that store “plot_display” values from expressions that use the built-in display.* constants.

The following example calculates an EMA of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) series with a user-specified length using reassignment and compound assignment operations. It declares a variable named ema and initializes it with a value of 0, and then reassigns the variable to store the value of nz(ema[1], close). Afterward, the script uses the [*=](https://www.tradingview.com/pine-script-reference/v6/#op_*=) operator to multiply the variable’s value by the value of (1.0 - alpha), and then calculates the final value by using the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator to add the result of alpha * close:
