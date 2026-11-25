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
  - by-subject/python/3/python-3-library-decimal-7.md
  - by-subject/python/3/python-3-library-decimal-9.md
---

# decimal — Decimal fixed-point and floating-point arithmetic

> Source: https://docs.python.org/3/library/decimal.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use decimal — Decimal fixed-point and floating-point arithmetic: Decimal objects   class decimal.Decimal(value='0', context=.

## Decimal objects   class decimal.Decimal(value='0', context=None) (cont. 7)

logical_invert() is a logical operation. The result is the digit-wise inversion of the operand.    logical_or(other, context=None)

logical_or() is a logical operation which takes two logical operands (see Logical operands). The result is the digit-wise or of the two operands.    logical_xor(other, context=None)

logical_xor() is a logical operation which takes two logical operands (see Logical operands). The result is the digit-wise exclusive or of the two operands.    max(other, context=None)

Like max(self, other) except that the context rounding rule is applied before returning and that NaN values are either signaled or ignored (depending on the context and whether they are signaling or quiet).    max_mag(other, context=None)

Similar to the max() method, but the comparison is done using the absolute values of the operands.    min(other, context=None)

Like min(self, other) except that the context rounding rule is applied before returning and that NaN values are either signaled or ignored (depending on the context and whether they are signaling or quiet).    min_mag(other, context=None)

Similar to the min() method, but the comparison is done using the absolute values of the operands.    next_minus(context=None)

Return the largest number representable in the given context (or in the current thread’s context if no context is given) that is smaller than the given operand.    next_plus(context=None)

Return the smallest number representable in the given context (or in the current thread’s context if no context is given) that is larger than the given operand.    next_toward(other, context=None)

## Decimal objects   class decimal.Decimal(value='0', context=None) (cont. 8)

If the two operands are unequal, return the number closest to the first operand in the direction of the second operand. If both operands are numerically equal, return a copy of the first operand with the sign set to be the same as the sign of the second operand.    normalize(context=None)

Used for producing canonical values of an equivalence class within either the current context or the specified context.

This has the same semantics as the unary plus operation, except that if the final result is finite it is reduced to its simplest form, with all trailing zeros removed and its sign preserved. That is, while the coefficient is non-zero and a multiple of ten the coefficient is divided by ten and the exponent is incremented by 1. Otherwise (the coefficient is zero) the exponent is set to 0. In all cases the sign is unchanged.

For example, Decimal('32.100') and Decimal('0.321000e+2') both normalize to the equivalent value Decimal('32.1').

Note that rounding is applied before reducing to simplest form.

In the latest versions of the specification, this operation is also known as reduce.    number_class(context=None)

Return a string describing the class of the operand. The returned value is one of the following ten strings.
- "-Infinity", indicating that the operand is negative infinity.
- "-Normal", indicating that the operand is a negative normal number.
- "-Subnormal", indicating that the operand is negative and subnormal.
- "-Zero", indicating that the operand is a negative zero.
- "+Zero", indicating that the operand is a positive zero.
- "+Subnormal", indicating that the operand is positive and subnormal.
- "+Normal", indicating that the operand is a positive normal number.
- "+Infinity", indicating that the operand is positive infinity.
- "NaN", indicating that the operand is a quiet NaN (Not a Number).
- "sNaN", indicating that the operand is a signaling NaN.     quantize(exp, rounding=None, context=None)
