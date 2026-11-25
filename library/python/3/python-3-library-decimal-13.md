---
title: "decimal — Decimal fixed-point and floating-point arithmetic: Context objects (cont. 4)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/decimal.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use decimal — Decimal fixed-point and floating-point arithmetic: Context objects (cont. 4)."
relates_to:
  - by-subject/python/3/python-3-library-decimal.md
  - by-subject/python/3/python-3-library-decimal-12.md
  - by-subject/python/3/python-3-library-decimal-14.md
---

# decimal — Decimal fixed-point and floating-point arithmetic

> Source: https://docs.python.org/3/library/decimal.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use decimal — Decimal fixed-point and floating-point arithmetic: Context objects (cont. 4).

## Context objects (cont. 4)

This is useful because constants are often given to a greater precision than is needed by the application. Another benefit is that rounding immediately eliminates unintended effects from digits beyond the current precision. In the following example, using unrounded inputs means that adding zero to a sum can change the result:

```
>>> getcontext().prec = 3
>>> Decimal('3.4445') + Decimal('1.0023')
Decimal('4.45')
>>> Decimal('3.4445') + Decimal(0) + Decimal('1.0023')
Decimal('4.44')

```

This method implements the to-number operation of the IBM specification. If the argument is a string, no leading or trailing whitespace or underscores are permitted.    create_decimal_from_float(f, /)

Creates a new Decimal instance from a float f but rounding using self as the context. Unlike the Decimal.from_float() class method, the context precision, rounding method, flags, and traps are applied to the conversion.

```
>>> context = Context(prec=5, rounding=ROUND_DOWN)
>>> context.create_decimal_from_float(math.pi)
Decimal('3.1415')
>>> context = Context(prec=5, traps=[Inexact])
>>> context.create_decimal_from_float(math.pi)
Traceback (most recent call last):
    ...
decimal.Inexact: None

```

Added in version 3.1.     Etiny()

Returns a value equal to Emin - prec + 1 which is the minimum exponent value for subnormal results. When underflow occurs, the exponent is set to Etiny.    Etop()

Returns a value equal to Emax - prec + 1.

The usual approach to working with decimals is to create Decimal instances and then apply arithmetic operations which take place within the current context for the active thread. An alternative approach is to use context methods for calculating within a specific context. The methods are similar to those for the Decimal class and are only briefly recounted here.   abs(x, /)

Returns the absolute value of x.    add(x, y, /)

Return the sum of x and y.    canonical(x, /)

## Context objects (cont. 5)

Returns the same Decimal object x.    compare(x, y, /)

Compares x and y numerically.    compare_signal(x, y, /)

Compares the values of the two operands numerically.    compare_total(x, y, /)

Compares two operands using their abstract representation.    compare_total_mag(x, y, /)

Compares two operands using their abstract representation, ignoring sign.    copy_abs(x, /)

Returns a copy of x with the sign set to 0.    copy_negate(x, /)

Returns a copy of x with the sign inverted.    copy_sign(x, y, /)

Copies the sign from y to x.    divide(x, y, /)

Return x divided by y.    divide_int(x, y, /)

Return x divided by y, truncated to an integer.    divmod(x, y, /)

Divides two numbers and returns the integer part of the result.    exp(x, /)

Returns e ** x.    fma(x, y, z, /)

Returns x multiplied by y, plus z.    is_canonical(x, /)

Returns True if x is canonical; otherwise returns False.    is_finite(x, /)

Returns True if x is finite; otherwise returns False.    is_infinite(x, /)

Returns True if x is infinite; otherwise returns False.    is_nan(x, /)

Returns True if x is a qNaN or sNaN; otherwise returns False.    is_normal(x, /)

Returns True if x is a normal number; otherwise returns False.    is_qnan(x, /)

Returns True if x is a quiet NaN; otherwise returns False.    is_signed(x, /)

Returns True if x is negative; otherwise returns False.    is_snan(x, /)

Returns True if x is a signaling NaN; otherwise returns False.    is_subnormal(x, /)

Returns True if x is subnormal; otherwise returns False.    is_zero(x, /)

Returns True if x is a zero; otherwise returns False.    ln(x, /)

Returns the natural (base e) logarithm of x.    log10(x, /)

Returns the base 10 logarithm of x.    logb(x, /)

Returns the exponent of the magnitude of the operand’s MSD.    logical_and(x, y, /)

Applies the logical operation and between each operand’s digits.    logical_invert(x, /)

Invert all the digits in x.    logical_or(x, y, /)
