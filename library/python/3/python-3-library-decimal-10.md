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
  - by-subject/python/3/python-3-library-decimal-9.md
  - by-subject/python/3/python-3-library-decimal-11.md
---

# decimal — Decimal fixed-point and floating-point arithmetic

> Source: https://docs.python.org/3/library/decimal.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use decimal — Decimal fixed-point and floating-point arithmetic: Decimal objects   class decimal.Decimal(value='0', context=.

## Decimal objects   class decimal.Decimal(value='0', context=None) (cont. 11)

For example, this converts Decimal('123E+1') to Decimal('1.23E+3').    to_integral(rounding=None, context=None)

Identical to the to_integral_value() method. The to_integral name has been kept for compatibility with older versions.    to_integral_exact(rounding=None, context=None)

Round to the nearest integer, signaling Inexact or Rounded as appropriate if rounding occurs. The rounding mode is determined by the rounding parameter if given, else by the given context. If neither parameter is given then the rounding mode of the current context is used.    to_integral_value(rounding=None, context=None)

Round to the nearest integer without signaling Inexact or Rounded. If given, applies rounding; otherwise, uses the rounding method in either the supplied context or the current context.

Decimal numbers can be rounded using the [round()](https://docs.python.org/3/builtins/functions.html#round) function:   round(number)    round(number, ndigits)

If ndigits is not given or None, returns the nearest [int](https://docs.python.org/3/builtins/functions.html#int) to number, rounding ties to even, and ignoring the rounding mode of the Decimal context. Raises [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError) if number is an infinity or [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) if it is a (quiet or signaling) NaN.

## Decimal objects   class decimal.Decimal(value='0', context=None) (cont. 12)

If ndigits is an [int](https://docs.python.org/3/builtins/functions.html#int), the context’s rounding mode is respected and a Decimal representing number rounded to the nearest multiple of Decimal('1E-ndigits') is returned; in this case, round(number, ndigits) is equivalent to self.quantize(Decimal('1E-ndigits')). Returns Decimal('NaN') if number is a quiet NaN. Raises InvalidOperation if number is an infinity, a signaling NaN, or if the length of the coefficient after the quantize operation would be greater than the current context’s precision. In other words, for the non-corner cases:
- if ndigits is positive, return number rounded to ndigits decimal places;
- if ndigits is zero, return number rounded to the nearest integer;
- if ndigits is negative, return number rounded to the nearest multiple of 10**abs(ndigits).

For example:

```
>>> from decimal import Decimal, getcontext, ROUND_DOWN
>>> getcontext().rounding = ROUND_DOWN
>>> round(Decimal('3.75'))     # context rounding ignored
4
>>> round(Decimal('3.5'))      # round-ties-to-even
4
>>> round(Decimal('3.75'), 0)  # uses the context rounding
Decimal('3')
>>> round(Decimal('3.75'), 1)
Decimal('3.7')
>>> round(Decimal('3.75'), -1)
Decimal('0E+1')

```

## Logical operands

The logical_and(), logical_invert(), logical_or(), and logical_xor() methods expect their arguments to be logical operands. A logical operand is a Decimal instance whose exponent and sign are both zero, and whose digits are all either 0 or 1.
