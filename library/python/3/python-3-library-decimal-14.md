---
title: "decimal — Decimal fixed-point and floating-point arithmetic: Context objects (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/decimal.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use decimal — Decimal fixed-point and floating-point arithmetic: Context objects (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-library-decimal.md
  - by-subject/python/3/python-3-library-decimal-13.md
  - by-subject/python/3/python-3-library-decimal-15.md
---

# decimal — Decimal fixed-point and floating-point arithmetic

> Source: https://docs.python.org/3/library/decimal.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use decimal — Decimal fixed-point and floating-point arithmetic: Context objects (cont. 6).

## Context objects (cont. 6)

Applies the logical operation or between each operand’s digits.    logical_xor(x, y, /)

Applies the logical operation xor between each operand’s digits.    max(x, y, /)

Compares two values numerically and returns the maximum.    max_mag(x, y, /)

Compares the values numerically with their sign ignored.    min(x, y, /)

Compares two values numerically and returns the minimum.    min_mag(x, y, /)

Compares the values numerically with their sign ignored.    minus(x, /)

Minus corresponds to the unary prefix minus operator in Python.    multiply(x, y, /)

Return the product of x and y.    next_minus(x, /)

Returns the largest representable number smaller than x.    next_plus(x, /)

Returns the smallest representable number larger than x.    next_toward(x, y, /)

Returns the number closest to x, in direction towards y.    normalize(x, /)

Reduces x to its simplest form.    number_class(x, /)

Returns an indication of the class of x.    plus(x, /)

Plus corresponds to the unary prefix plus operator in Python. This operation applies the context precision and rounding, so it is not an identity operation.    power(x, y, modulo=None)

Return x to the power of y, reduced modulo modulo if given.

With two arguments, compute x**y. If x is negative then y must be integral. The result will be inexact unless y is integral and the result is finite and can be expressed exactly in ‘precision’ digits. The rounding mode of the context is used. Results are always correctly rounded in the Python version.

Decimal(0) ** Decimal(0) results in InvalidOperation, and if InvalidOperation is not trapped, then results in Decimal('NaN').

Changed in version 3.3: The C module computes power() in terms of the correctly rounded exp() and ln() functions. The result is well-defined but only “almost always correctly rounded”.

## Context objects (cont. 7)

With three arguments, compute (x**y) % modulo. For the three argument form, the following restrictions on the arguments hold:
- all three arguments must be integral
- y must be nonnegative
- at least one of x or y must be nonzero
- modulo must be nonzero and have at most ‘precision’ digits

The value resulting from Context.power(x, y, modulo) is equal to the value that would be obtained by computing (x**y) % modulo with unbounded precision, but is computed more efficiently. The exponent of the result is zero, regardless of the exponents of x, y and modulo. The result is always exact.    quantize(x, y, /)

Returns a value equal to x (rounded), having the exponent of y.    radix()

Just returns 10, as this is Decimal, :)    remainder(x, y, /)

Returns the remainder from integer division.

The sign of the result, if non-zero, is the same as that of the original dividend.    remainder_near(x, y, /)

Returns x - y * n, where n is the integer nearest the exact value of x / y (if the result is 0 then its sign will be the sign of x).    rotate(x, y, /)

Returns a rotated copy of x, y times.    same_quantum(x, y, /)

Returns True if the two operands have the same exponent.    scaleb(x, y, /)

Returns the first operand after adding the second value its exp.    shift(x, y, /)

Returns a shifted copy of x, y times.    sqrt(x, /)

Square root of a non-negative number to context precision.    subtract(x, y, /)

Return the difference between x and y.    to_eng_string(x, /)

Convert to a string, using engineering notation if an exponent is needed.

Engineering notation has an exponent which is a multiple of 3. This can leave up to 3 digits to the left of the decimal place and may require the addition of either one or two trailing zeros.    to_integral_exact(x, /)

Rounds to an integer.    to_sci_string(x, /)

Converts a number to a string using scientific notation.
