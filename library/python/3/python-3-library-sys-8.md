---
title: "sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 14)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/sys.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 14)."
relates_to:
  - by-subject/python/3/python-3-library-sys.md
  - by-subject/python/3/python-3-library-sys-7.md
  - by-subject/python/3/python-3-library-sys-9.md
---

# sys — System-specific parameters and functions

> Source: https://docs.python.org/3/library/sys.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use sys — System-specific parameters and functions: sys — System-specific parameters and functions (continued 14).

## sys — System-specific parameters and functions (continued 14)

|   flags.debug   |   [-d](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.inspect   |   [-i](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.context_aware_warnings   |   [-X context_aware_warnings](by-subject/python/3/python-3-using-cmdline.md) and [PYTHON_CONTEXT_AWARE_WARNINGS](by-subject/python/3/python-3-using-cmdline.md) |
|   flags.lazy_imports   |   [-X lazy_imports](by-subject/python/3/python-3-using-cmdline.md) and [PYTHON_LAZY_IMPORTS](by-subject/python/3/python-3-using-cmdline.md) (1 for all, -1 otherwise; not changed by set_lazy_imports()) |

Changed in version 3.2: Added quiet attribute for the new [-q](by-subject/python/3/python-3-using-cmdline.md) flag.

Added in version 3.2.3: The hash_randomization attribute.

Changed in version 3.3: Removed obsolete division_warning attribute.

Changed in version 3.4: Added isolated attribute for [-I](by-subject/python/3/python-3-using-cmdline.md) isolated flag.

Changed in version 3.7: Added the dev_mode attribute for the new [Python Development Mode](https://docs.python.org/3/library/devmode.html#devmode) and the utf8_mode attribute for the new [-X](by-subject/python/3/python-3-using-cmdline.md) utf8 flag.

Changed in version 3.10: Added warn_default_encoding attribute for [-X](by-subject/python/3/python-3-using-cmdline.md) warn_default_encoding flag.

Changed in version 3.11: Added the safe_path attribute for [-P](by-subject/python/3/python-3-using-cmdline.md) option.

Changed in version 3.11: Added the int_max_str_digits attribute.

Changed in version 3.13: Added the gil attribute.

Changed in version 3.14: Added the thread_inherit_context attribute.

Changed in version 3.14: Added the context_aware_warnings attribute.

Changed in version 3.15: Added the lazy_imports attribute.     sys.float_info

## sys — System-specific parameters and functions (continued 15)

A [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) holding information about the float type. It contains low level information about the precision and internal representation. The values correspond to the various floating-point constants defined in the standard header file float.h for the ‘C’ programming language; see section 5.2.4.2.2 of the 1999 ISO/IEC C standard [ [C99] ](#c99), ‘Characteristics of floating types’, for details.

## sys — System-specific parameters and functions (continued 16)

 Attributes of the float_info [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple)
|  attribute |   float.h macro |   explanation |
|   float_info.epsilon   |   DBL_EPSILON |   difference between 1.0 and the least value greater than 1.0 that is representable as a float.  See also [math.ulp()](https://docs.python.org/3/library/math.html#math.ulp).  |
|   float_info.dig   |   DBL_DIG |   The maximum number of decimal digits that can be faithfully represented in a float; see below. |
|   float_info.mant_dig   |   DBL_MANT_DIG |   Float precision: the number of base-radix digits in the significand of a float. |
|   float_info.max   |   DBL_MAX |   The maximum representable positive finite float. |
|   float_info.max_exp   |   DBL_MAX_EXP |   The maximum integer e such that radix(e-1) is a representable finite float. |
|   float_info.max_10_exp   |   DBL_MAX_10_EXP |   The maximum integer e such that 10e is in the range of representable finite floats. |
|   float_info.min   |   DBL_MIN |   The minimum representable positive normalized float.  Use [math.ulp(0.0)](https://docs.python.org/3/library/math.html#math.ulp) to get the smallest positive denormalized representable float.  |
|   float_info.min_exp   |   DBL_MIN_EXP |   The minimum integer e such that radix(e-1) is a normalized float. |
|   float_info.min_10_exp   |   DBL_MIN_10_EXP |   The minimum integer e such that 10e is a normalized float. |
|   float_info.radix   |   FLT_RADIX |   The radix of exponent representation. |
|   float_info.rounds   |   FLT_ROUNDS |   An integer representing the rounding mode for floating-point arithmetic. This reflects the value of the system FLT_ROUNDS macro at interpreter startup time:
-  -1: indeterminable
-  0: toward zero
-  1: to nearest
-  2: toward positive infinity
-  3: toward negative infinity   All other values for FLT_ROUNDS characterize implementation-defined rounding behavior.  |
