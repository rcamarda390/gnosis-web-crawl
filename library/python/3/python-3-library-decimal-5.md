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
  - by-subject/python/3/python-3-library-decimal-4.md
  - by-subject/python/3/python-3-library-decimal-6.md
---

# decimal — Decimal fixed-point and floating-point arithmetic

> Source: https://docs.python.org/3/library/decimal.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use decimal — Decimal fixed-point and floating-point arithmetic: Decimal objects   class decimal.Decimal(value='0', context=.

## Decimal objects   class decimal.Decimal(value='0', context=None) (cont. 1)

The context precision does not affect how many digits are stored. That is determined exclusively by the number of digits in value. For example, Decimal('3.00000') records all five zeros even if the context precision is only three.

The purpose of the context argument is determining what to do if value is a malformed string. If the context traps InvalidOperation, an exception is raised; otherwise, the constructor returns a new Decimal with the value of NaN.

Once constructed, Decimal objects are immutable.

Changed in version 3.2: The argument to the constructor is now permitted to be a [float](https://docs.python.org/3/builtins/functions.html#float) instance.

Changed in version 3.3: [float](https://docs.python.org/3/builtins/functions.html#float) arguments raise an exception if the FloatOperation trap is set. By default the trap is off.

Changed in version 3.6: Underscores are allowed for grouping, as with integral and floating-point literals in code.

Decimal floating-point objects share many properties with the other built-in numeric types such as [float](https://docs.python.org/3/builtins/functions.html#float) and [int](https://docs.python.org/3/builtins/functions.html#int). All of the usual math operations and special methods apply. Likewise, decimal objects can be copied, pickled, printed, used as dictionary keys, used as set elements, compared, sorted, and coerced to another type (such as float or int).

There are some small differences between arithmetic on Decimal objects and arithmetic on integers and floats. When the remainder operator % is applied to Decimal objects, the sign of the result is the sign of the dividend rather than the sign of the divisor:

```
>>> (-7) % 4
1
>>> Decimal(-7) % Decimal(4)
Decimal('-3')

```

The integer division operator // behaves analogously, returning the integer part of the true quotient (truncating towards zero) rather than its floor, so as to preserve the usual identity x == (x // y) * y + x % y:

## Decimal objects   class decimal.Decimal(value='0', context=None) (cont. 2)

```
>>> -7 // 4
-2
>>> Decimal(-7) // Decimal(4)
Decimal('-1')

```

The % and // operators implement the remainder and divide-integer operations (respectively) as described in the specification.

Decimal objects cannot generally be combined with floats or instances of [fractions.Fraction](https://docs.python.org/3/library/fractions.html#fractions.Fraction) in arithmetic operations: an attempt to add a Decimal to a [float](https://docs.python.org/3/builtins/functions.html#float), for example, will raise a [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError). However, it is possible to use Python’s comparison operators to compare a Decimal instance x with another number y. This avoids confusing results when doing equality comparisons between numbers of different types.

Changed in version 3.2: Mixed-type comparisons between Decimal instances and other numeric types are now fully supported.

In addition to the standard numeric properties, decimal floating-point objects also have a number of specialized methods:   adjusted()

Return the adjusted exponent after shifting out the coefficient’s rightmost digits until only the lead digit remains: Decimal('321e+5').adjusted() returns seven. Used for determining the position of the most significant digit with respect to the decimal point.    as_integer_ratio()

Return a pair (n, d) of integers that represent the given Decimal instance as a fraction, in lowest terms and with a positive denominator:

```
>>> Decimal('-3.14').as_integer_ratio()
(-157, 50)

```

The conversion is exact. Raise OverflowError on infinities and ValueError on NaNs.

Added in version 3.6.    as_tuple()

Return a [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) representation of the number: DecimalTuple(sign, digits, exponent).    canonical()

Return the canonical encoding of the argument. Currently, the encoding of a Decimal instance is always canonical, so this operation returns its argument unchanged.    compare(other, context=None)
