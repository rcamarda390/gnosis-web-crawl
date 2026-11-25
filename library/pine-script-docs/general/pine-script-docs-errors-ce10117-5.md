---
title: "pine-script-docs errors--CE10117: Swapping constant expressions and values"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Swapping constant expressions and values."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-6.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Swapping constant expressions and values.

## Swapping constant expressions and values

When possible, the compiler automatically evaluates expressions that return constant values during translation. Rather than including tokens to represent each part of a constant expression in the script’s IL form, the compiler embeds the expression’s final value into the translated code. This optimization prevents the script from repeatedly recalculating the result at runtime. Therefore, replacing a constant expression with a literal value in the source code typically does not affect the size of the compiled script.

Similarly, if an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) or [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure or a conditional expression relies on a constant true or false condition, the compiler often simplifies the logic by replacing it with tokens for only the calculations that the script consistently executes. Therefore, manually simplifying such logic has little to no effect on the compiled script’s size.

The following example script assigns an expression that returns a “const int” value to a variable. It then checks the expression fixedValue == 6 in an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure and adds 10 to the variable’s value if the expression evaluates to true:

```
//@version=6
indicator("Constant expressions demo")

int fixedValue = (1 + 2) * 10 / 5

if fixedValue == 6
    fixedValue += 10
else
    fixedValue := 0

plot(fixedValue, "16")
```

The above script plots a constant value of 16. The fixedValue variable is initially assigned a value of 6, so the fixedValue == 6 condition always evaluates to true, thus causing the variable’s final value to change to 16 on each bar. The compiler recognizes this pattern in the code and simplifies the logic to fixedValue = 16. Therefore, the script has the same IL translation as the script below:

```
//@version=6
indicator("Constant expressions demo")

int fixedValue = 16

plot(fixedValue, "16")
```

## Reducing identical expressions and functions

If the compiler detects that multiple expressions are structurally identical and consistently evaluate to the same value, it automatically reduces the duplicate expressions to avoid repetitive calculations when possible. Rather than including tokens for each repetition, the compiler assigns the translated expression to an internal variable, then uses that variable in all code that requires the expression’s result. This optimization helps conserve compiled tokens and potentially reduce the script’s runtime.

Therefore, manually reducing the repetition of expressions that the compiler can automatically replace has little to no effect on the size of a compiled script.

NoteThis optimization does not apply to all expressions that might appear identical in the source code. For example, it does not affect repeated expressions that rely on [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) calls, or most imported [library functions](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md). Likewise, it does not typically affect equivalent expressions that list operations, values, or variables in different orders. Therefore, manually reducing such expressions can help reduce the compiled size.

The following script shows a scenario in which removing repeated expressions does not affect the size of the compiled code. The script defines a posPercent() function, which calculates the percentage of positive values in a series over a specified length. The script plots the results of seven calls to the function, each using identical arguments:
