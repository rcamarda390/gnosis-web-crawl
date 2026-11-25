---
title: "decimal — Decimal fixed-point and floating-point arithmetic: Constants   decimal.SPEC_VERSION"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/decimal.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use decimal — Decimal fixed-point and floating-point arithmetic: Constants   decimal.SPEC_VERSION."
relates_to:
  - by-subject/python/3/python-3-library-decimal.md
  - by-subject/python/3/python-3-library-decimal-14.md
  - by-subject/python/3/python-3-library-decimal-16.md
---

# decimal — Decimal fixed-point and floating-point arithmetic

> Source: https://docs.python.org/3/library/decimal.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use decimal — Decimal fixed-point and floating-point arithmetic: Constants   decimal.SPEC_VERSION.

## Constants   decimal.SPEC_VERSION

The highest version of the General Decimal Arithmetic Specification that this implementation complies with. See [https://speleotrove.com/decimal/decarith.html](https://speleotrove.com/decimal/decarith.html) for the specification.

Added in version 3.15.

The following constants are only relevant for the C module. They are also included in the pure Python version for compatibility.

|  |   32-bit |   64-bit |
|   decimal.MAX_PREC   |   425000000 |   999999999999999999 |
|   decimal.MAX_EMAX   |   425000000 |   999999999999999999 |
|   decimal.MIN_EMIN   |   -425000000 |   -999999999999999999 |
|   decimal.MIN_ETINY   |   -849999999 |   -1999999999999999997 |
|   decimal.IEEE_CONTEXT_MAX_BITS   |   256 |   512 |       decimal.HAVE_THREADS

The value is True. Deprecated, because Python now always has threads.

Deprecated since version 3.9.     decimal.HAVE_CONTEXTVAR

The default value is True. If Python is [configured using the --without-decimal-contextvar option](https://docs.python.org/3/using/configure.html#cmdoption-without-decimal-contextvar), the C version uses a thread-local rather than a coroutine-local context and the value is False. This is slightly faster in some nested context scenarios.

Added in version 3.8.3.

## Rounding modes   decimal.ROUND_CEILING

Round towards Infinity.    decimal.ROUND_DOWN

Round towards zero.    decimal.ROUND_FLOOR

Round towards -Infinity.    decimal.ROUND_HALF_DOWN

Round to nearest with ties going towards zero.    decimal.ROUND_HALF_EVEN

Round to nearest with ties going to nearest even integer.    decimal.ROUND_HALF_UP

Round to nearest with ties going away from zero.    decimal.ROUND_UP

Round away from zero.    decimal.ROUND_05UP

Round away from zero if last digit after rounding towards zero would have been 0 or 5; otherwise round towards zero.

## Signals

Signals represent conditions that arise during computation. Each corresponds to one context flag and one context trap enabler.

The context flag is set whenever the condition is encountered. After the computation, flags may be checked for informational purposes (for instance, to determine whether a computation was exact). After checking the flags, be sure to clear all flags before starting the next computation.

If the context’s trap enabler is set for the signal, then the condition causes a Python exception to be raised. For example, if the DivisionByZero trap is set, then a DivisionByZero exception is raised upon encountering the condition.   class decimal.Clamped

Altered an exponent to fit representation constraints.

Typically, clamping occurs when an exponent falls outside the context’s Emin and Emax limits. If possible, the exponent is reduced to fit by adding zeros to the coefficient.    class decimal.DecimalException

Base class for other signals and a subclass of [ArithmeticError](https://docs.python.org/3/builtins/exceptions.html#ArithmeticError).    class decimal.DivisionByZero

Signals the division of a non-infinite number by zero.

Can occur with division, modulo division, or when raising a number to a negative power. If this signal is not trapped, returns Infinity or -Infinity with the sign determined by the inputs to the calculation.    class decimal.Inexact

Indicates that rounding occurred and the result is not exact.

Signals when non-zero digits were discarded during rounding. The rounded result is returned. The signal flag or trap is used to detect when results are inexact.    class decimal.InvalidOperation

An invalid operation was performed.

Indicates that an operation was requested that does not make sense. If not trapped, returns NaN. Possible causes include:
