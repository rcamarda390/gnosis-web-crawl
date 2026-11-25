---
title: "Operators: Arithmetic operators"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Operators: Arithmetic operators."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-3.md
---

# Operators

> Source: https://www.tradingview.com/pine-script-docs/language/operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Operators: Arithmetic operators.

## Arithmetic operators

There are five arithmetic operators in Pine Script®:

|  Operator |  Meaning |
|  + |  Addition and string concatenation |
|  - |  Subtraction |
|  * |  Multiplication |
|  / |  Division |
|  % |  Modulo (remainder after division) |

The arithmetic operators above are all binary, meaning they need two operands — or values — to work on, as in the example operation 1 + 2. The + and - can also be unary operators, which means they work on one operand, as in the example values -1 or +1.

If both operands are numbers but at least one of these is of [float](https://www.tradingview.com/pine-script-reference/v6/#type_float) type, the result will also be a [float](https://www.tradingview.com/pine-script-reference/v6/#type_float). If both operands are of [int](https://www.tradingview.com/pine-script-reference/v6/#type_int) type, the result will also be an [int](https://www.tradingview.com/pine-script-reference/v6/#type_int). If at least one operand is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), the result is also [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

Note that when using the division operator with “int” operands, if the two “int” values are not evenly divisible, the result of the division is always a number with a fractional value, e.g., 5/2 = 2.5. To discard the fractional remainder, wrap the division with the [int()](https://www.tradingview.com/pine-script-reference/v6/#fun_int) function, or round the result using [math.round()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.round), [math.floor()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.floor), or [math.ceil()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.ceil).

The + operator also serves as the concatenation operator for strings. "EUR"+"USD" yields the "EURUSD" string.

## Arithmetic operators (cont. 1)

The % operator calculates the modulo by rounding down the quotient to the lowest possible value. Here is an easy example that helps illustrate how the modulo is calculated behind the scenes:

```
//@version=6
indicator("Modulo function")
modulo(series int a, series int b) =>
    a - b * math.floor(nz(a/b))
plot(modulo(-1, 100))
```

## Comparison operators

There are six comparison operators in Pine Script:

|  Operator |  Meaning |
|  < |  Less Than |
|  <= |  Less Than or Equal To |
|  != |  Not Equal |
|  == |  Equal |
|  > |  Greater Than |
|  >= |  Greater Than or Equal To |

Comparison operations are binary, and return a result of type “bool”, i.e., [true](https://www.tradingview.com/pine-script-reference/v6/#const_true) or [false](https://www.tradingview.com/pine-script-reference/v6/#const_false). The == equal and != not equal operators can work with operands of any fundamental type, such as colors and strings, while the other comparison operators are only applicable to numerical values. Therefore, "a" != "b" is a valid comparison, but "a" > "b" is invalid.

Examples:

```
1 > 2  // false
1 != 1 // false
close >= open  // Depends on values of `close` and `open`
```

## Logical operators

There are three logical operators in Pine Script:

|  Operator |  Meaning |
|  not |  Negation |
|  and |  Logical Conjunction |
|  or |  Logical Disjunction |

The operator not is unary. When applied to a true, operand the result will be false, and vice versa.

and operator truth table:

|  a |  b |  a and b |
|  true |  true |  true |
|  true |  false |  false |
|  false |  true |  false |
|  false |  false |  false |

or operator truth table:

|  a |  b |  a or b |
|  true |  true |  true |
|  true |  false |  true |
|  false |  true |  true |
|  false |  false |  false |
