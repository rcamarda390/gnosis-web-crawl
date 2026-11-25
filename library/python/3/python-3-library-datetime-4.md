---
title: "datetime — Basic date and time types: timedelta objects (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: timedelta objects (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-3.md
  - by-subject/python/3/python-3-library-datetime-5.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: timedelta objects (cont. 2).

## timedelta objects (cont. 2)

|  Operation |   Result |
|  t1 = t2 + t3 |   Sum of t2 and t3. Afterwards t1 - t2 == t3 and t1 - t3 == t2 are true. (1) |
|  t1 = t2 - t3 |   Difference of t2 and t3. Afterwards t1 == t2 - t3 and t2 == t1 + t3 are true. (1)(6) |
|  t1 = t2 * i or t1 = i * t2 |   Delta multiplied by an integer. Afterwards t1 // i == t2 is true, provided i != 0. |
|  |   In general, t1 * i == t1 * (i-1) + t1 is true. (1) |
|  t1 = t2 * f or t1 = f * t2 |   Delta multiplied by a float. The result is rounded to the nearest multiple of timedelta.resolution using round-half-to-even. |
|  f = t2 / t3 |   Division (3) of overall duration t2 by interval unit t3. Returns a [float](https://docs.python.org/3/builtins/functions.html#float) object. |
|  t1 = t2 / f or t1 = t2 / i |   Delta divided by a float or an int. The result is rounded to the nearest multiple of timedelta.resolution using round-half-to-even. |
|  t1 = t2 // i or t1 = t2 // t3 |   The floor is computed and the remainder (if any) is thrown away. In the second case, an integer is returned. (3) |
|  t1 = t2 % t3 |   The remainder is computed as a timedelta object. (3) |
|  q, r = divmod(t1, t2) |   Computes the quotient and the remainder: q = t1 // t2 (3) and r = t1 % t2. q is an integer and r is a timedelta object. |
|  +t1 |   Returns a timedelta object with the same value. (2) |
|  -t1 |   Equivalent to timedelta(-t1.days, -t1.seconds, -t1.microseconds), and to t1 * -1. (1)(4) |
|  abs(t) |   Equivalent to +t when t.days >= 0, and to -t when t.days < 0. (2) |
|  str(t) |   Returns a string in the form [D day[s], ][H]H:MM:SS[.UUUUUU], where D is negative for negative t. (5) |
|  repr(t) |   Returns a string representation of the timedelta object as a constructor call with canonical attribute values. |

## timedelta objects (cont. 3)

Notes:
1. This is exact but may overflow.
1. This is exact and cannot overflow.
1. Division by zero raises [ZeroDivisionError](https://docs.python.org/3/builtins/exceptions.html#ZeroDivisionError).
1. -timedelta.max is not representable as a timedelta object.
1. String representations of timedelta objects are normalized similarly to their internal representation. This leads to somewhat unusual results for negative timedeltas. For example:

```
>>> timedelta(hours=-5)
datetime.timedelta(days=-1, seconds=68400)
>>> print(_)
-1 day, 19:00:00

```

1. The expression t2 - t3 will always be equal to the expression t2 + (-t3) except when t3 is equal to timedelta.max; in that case the former will produce a result while the latter will overflow.

In addition to the operations listed above, timedelta objects support certain additions and subtractions with date and datetime objects (see below).

Changed in version 3.2: Floor division and true division of a timedelta object by another timedelta object are now supported, as are remainder operations and the [divmod()](https://docs.python.org/3/builtins/functions.html#divmod) function. True division and multiplication of a timedelta object by a [float](https://docs.python.org/3/builtins/functions.html#float) object are now supported.

timedelta objects support equality and order comparisons.

In Boolean contexts, a timedelta object is considered to be true if and only if it isn’t equal to timedelta(0).

Instance methods:   timedelta.total_seconds()

Return the total number of seconds contained in the duration. Equivalent to td / timedelta(seconds=1). For interval units other than seconds, use the division form directly (for example, td / timedelta(microseconds=1)).

Note that for very large time intervals (greater than 270 years on most platforms) this method will lose microsecond accuracy.

Added in version 3.2.
