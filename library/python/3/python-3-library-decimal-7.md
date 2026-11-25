---
title: "decimal — Decimal fixed-point and floating-point arithmetic: Decimal objects   class decimal.Decimal(value='0', context="
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/decimal.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use decimal — Decimal fixed-point and floating-point arithmetic: Decimal objects   class decimal.Decimal(value='0', context=."
relates_to:
  - by-subject/python/3/python-3-library-decimal.md
  - by-subject/python/3/python-3-library-decimal-6.md
  - by-subject/python/3/python-3-library-decimal-8.md
---

# decimal — Decimal fixed-point and floating-point arithmetic

> Source: https://docs.python.org/3/library/decimal.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use decimal — Decimal fixed-point and floating-point arithmetic: Decimal objects   class decimal.Decimal(value='0', context=.

## Decimal objects   class decimal.Decimal(value='0', context=None) (cont. 5)

From Python 3.2 onwards, a Decimal instance can also be constructed directly from a [float](https://docs.python.org/3/builtins/functions.html#float).

```
>>> Decimal.from_float(0.1)
Decimal('0.1000000000000000055511151231257827021181583404541015625')
>>> Decimal.from_float(float('nan'))
Decimal('NaN')
>>> Decimal.from_float(float('inf'))
Decimal('Infinity')
>>> Decimal.from_float(float('-inf'))
Decimal('-Infinity')

```

Added in version 3.1.     classmethod from_number(number, /)

Alternative constructor that only accepts instances of [float](https://docs.python.org/3/builtins/functions.html#float), [int](https://docs.python.org/3/builtins/functions.html#int) or Decimal, but not strings or tuples.

```
>>> Decimal.from_number(314)
Decimal('314')
>>> Decimal.from_number(0.1)
Decimal('0.1000000000000000055511151231257827021181583404541015625')
>>> Decimal.from_number(Decimal('3.14'))
Decimal('3.14')

```

Added in version 3.14.     fma(other, third, context=None)

Fused multiply-add. Return self*other+third with no rounding of the intermediate product self*other.

```
>>> Decimal(2).fma(3, 5)
Decimal('11')

```

     is_canonical()

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument is canonical and [False](https://docs.python.org/3/builtins/constants.html#False) otherwise. Currently, a Decimal instance is always canonical, so this operation always returns True.    is_finite()

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument is a finite number, and [False](https://docs.python.org/3/builtins/constants.html#False) if the argument is an infinity or a NaN.    is_infinite()

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument is either positive or negative infinity and [False](https://docs.python.org/3/builtins/constants.html#False) otherwise.    is_nan()

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument is a (quiet or signaling) NaN and [False](https://docs.python.org/3/builtins/constants.html#False) otherwise.    is_normal(context=None)

## Decimal objects   class decimal.Decimal(value='0', context=None) (cont. 6)

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument is a normal finite number. Return [False](https://docs.python.org/3/builtins/constants.html#False) if the argument is zero, subnormal, infinite or a NaN.    is_qnan()

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument is a quiet NaN, and [False](https://docs.python.org/3/builtins/constants.html#False) otherwise.    is_signed()

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument has a negative sign and [False](https://docs.python.org/3/builtins/constants.html#False) otherwise. Note that zeros and NaNs can both carry signs.    is_snan()

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument is a signaling NaN and [False](https://docs.python.org/3/builtins/constants.html#False) otherwise.    is_subnormal(context=None)

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument is subnormal, and [False](https://docs.python.org/3/builtins/constants.html#False) otherwise.    is_zero()

Return [True](https://docs.python.org/3/builtins/constants.html#True) if the argument is a (positive or negative) zero and [False](https://docs.python.org/3/builtins/constants.html#False) otherwise.    ln(context=None)

Return the natural (base e) logarithm of the operand. The result is correctly rounded using the ROUND_HALF_EVEN rounding mode.    log10(context=None)

Return the base ten logarithm of the operand. The result is correctly rounded using the ROUND_HALF_EVEN rounding mode.    logb(context=None)

For a nonzero number, return the adjusted exponent of its operand as a Decimal instance. If the operand is a zero then Decimal('-Infinity') is returned and the DivisionByZero flag is raised. If the operand is an infinity then Decimal('Infinity') is returned.    logical_and(other, context=None)

logical_and() is a logical operation which takes two logical operands (see Logical operands). The result is the digit-wise and of the two operands.    logical_invert(context=None)
