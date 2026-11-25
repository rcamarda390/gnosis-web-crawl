---
title: "decimal — Decimal fixed-point and floating-point arithmetic: Context objects (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/decimal.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use decimal — Decimal fixed-point and floating-point arithmetic: Context objects (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-decimal.md
  - by-subject/python/3/python-3-library-decimal-11.md
  - by-subject/python/3/python-3-library-decimal-13.md
---

# decimal — Decimal fixed-point and floating-point arithmetic

> Source: https://docs.python.org/3/library/decimal.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use decimal — Decimal fixed-point and floating-point arithmetic: Context objects (cont. 2).

## Context objects (cont. 2)

This context is most useful in multi-threaded environments. Changing one of the fields before threads are started has the effect of setting system-wide defaults. Changing the fields after threads have started is not recommended as it would require thread synchronization to prevent race conditions.

In single threaded environments, it is preferable to not use this context at all. Instead, simply create contexts explicitly as described below.

The default values are Context.prec=28, Context.rounding=ROUND_HALF_EVEN, and enabled traps for Overflow, InvalidOperation, and DivisionByZero.

In addition to the three supplied contexts, new contexts can be created with the Context constructor.   class decimal.Context(prec=None, rounding=None, Emin=None, Emax=None, capitals=None, clamp=None, flags=None, traps=None)

Creates a new context. If a field is not specified or is [None](https://docs.python.org/3/builtins/constants.html#None), the default values are copied from the DefaultContext. If the flags field is not specified or is None, all flags are cleared.   prec

An integer in the range 1, [MAX_PREC] that sets the precision for arithmetic operations in the context.    rounding

One of the constants listed in the section Rounding Modes.    traps  flags

Lists of any signals to be set. Generally, new contexts should only set traps and leave the flags clear.    Emin  Emax

Integers specifying the outer limits allowable for exponents. Emin must be in the range  [MIN_EMIN, 0], Emax in the range 0, [MAX_EMAX].    capitals

Either 0 or 1 (the default). If set to 1, exponents are printed with a capital E; otherwise, a lowercase e is used: Decimal('6.02e+23').    clamp

## Context objects (cont. 3)

Either 0 (the default) or 1. If set to 1, the exponent e of a Decimal instance representable in this context is strictly limited to the range Emin - prec + 1 <= e <= Emax - prec + 1. If clamp is 0 then a weaker condition holds: the adjusted exponent of the Decimal instance is at most Emax. When clamp is 1, a large normal number will, where possible, have its exponent reduced and a corresponding number of zeros added to its coefficient, in order to fit the exponent constraints; this preserves the value of the number but loses information about significant trailing zeros. For example:

```
>>> Context(prec=6, Emax=999, clamp=1).create_decimal('1.23e999')
Decimal('1.23000E+999')

```

A clamp value of 1 allows compatibility with the fixed-width decimal interchange formats specified in IEEE 754.

The Context class defines several general purpose methods as well as a large number of methods for doing arithmetic directly in a given context. In addition, for each of the Decimal methods described above (with the exception of the adjusted() and as_tuple() methods) there is a corresponding Context method. For example, for a Context instance C and Decimal instance x, C.exp(x) is equivalent to x.exp(context=C). Each Context method accepts a Python integer (an instance of [int](https://docs.python.org/3/builtins/functions.html#int)) anywhere that a Decimal instance is accepted.   clear_flags()

Resets all of the flags to 0.    clear_traps()

Resets all of the traps to 0.

Added in version 3.3.     copy()

Return a duplicate of the context.    copy_decimal(num, /)

Return a copy of the Decimal instance num.    create_decimal(num='0', /)

Creates a new Decimal instance from num but using self as context. Unlike the Decimal constructor, the context precision, rounding method, flags, and traps are applied to the conversion.
