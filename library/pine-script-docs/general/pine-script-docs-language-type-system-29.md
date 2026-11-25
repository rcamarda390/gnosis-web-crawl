---
title: "Type system: ​na​ value (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: ​na​ value (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-30.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: ​na​ value (cont. 1).

## ​na​ value (cont. 1)

Alternatively, we can use the [float()](https://www.tradingview.com/pine-script-reference/v6/#fun_float) function to explicitly cast the [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value’s type to “float”, causing the variable to automatically inherit the “float” type:

```
// This declaration does not cause an error, because `na` is cast to "float", and `myVar` inherits the type.
myVar = float(na)
```

Scripts can test whether the result from a variable or expression is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) by using the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na) function. The function returns true if the value or reference is undefined. Otherwise, it returns false. For example, the following [ternary operation](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) returns 0 if the value of myVar is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), or [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) if the value is defined:

```
//@variable Holds 0 if the the value of `myVar` is `na`; `close` otherwise.
float myClose = na(myVar) ? 0 : close
```

## ​na​ value (cont. 2)

It is crucial to note that scripts cannot directly compare values to [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), because by definition, [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values are undefined. The [==](https://www.tradingview.com/pine-script-reference/v6/#op_==), [!=](https://www.tradingview.com/pine-script-reference/v6/#op_!=) operators, and all other [comparison operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) always return false if at least one of the operands is a variable with an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value. Therefore, [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) comparisons can cause unexpected results. Additionally, if a script attempts to use [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) directly as an operand in any comparison operation, it causes a compilation error. For example:

```
// This line causes an error, because using `na` directly as an operand for the `==` operator is *not allowed*.
float myClose = myVar == na ? 0 : close
```
