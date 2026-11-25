---
title: "datetime — Basic date and time types: time objects"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: time objects."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-17.md
  - by-subject/python/3/python-3-library-datetime-19.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: time objects.

## time objects

A time object represents a (local) time of day, independent of any particular day, and subject to adjustment via a tzinfo object.   class datetime.time(hour=0, minute=0, second=0, microsecond=0, tzinfo=None, *, fold=0)

All arguments are optional. tzinfo may be None, or an instance of a tzinfo subclass. The remaining arguments must be integers in the following ranges:
- 0 <= hour < 24,
- 0 <= minute < 60,
- 0 <= second < 60,
- 0 <= microsecond < 1000000,
- fold in [0, 1].

If an argument outside those ranges is given, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised. All default to 0 except tzinfo, which defaults to None.

Class attributes:   time.min

The earliest representable time, time(0, 0, 0, 0).    time.max

The latest representable time, time(23, 59, 59, 999999).    time.resolution

The smallest possible difference between non-equal time objects, timedelta(microseconds=1), although note that arithmetic on time objects is not supported.

Instance attributes (read-only):   time.hour

In range(24).    time.minute

In range(60).    time.second

In range(60).    time.microsecond

In range(1000000).    time.tzinfo

The object passed as the tzinfo argument to the time constructor, or None if none was passed.    time.fold

In [0, 1]. Used to disambiguate wall times during a repeated interval. (A repeated interval occurs when clocks are rolled back at the end of daylight saving time or when the UTC offset for the current zone is decreased for political reasons.) The values 0 and 1 represent, respectively, the earlier and later of the two moments with the same wall time representation.

Added in version 3.6.

time objects support equality and order comparisons, where a is considered less than b when a precedes b in time.

## time objects (cont. 1)

Naive and aware time objects are never equal. Order comparison between naive and aware time objects raises [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError).

If both comparands are aware, and have the same tzinfo attribute, the tzinfo and fold attributes are ignored and the base times are compared. If both comparands are aware and have different tzinfo attributes, the comparands are first adjusted by subtracting their UTC offsets (obtained from self.utcoffset()).

Changed in version 3.3: Equality comparisons between aware and naive time instances don’t raise [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError).

In Boolean contexts, a time object is always considered to be true.

Changed in version 3.5: Before Python 3.5, a time object was considered to be false if it represented midnight in UTC. This behavior was considered obscure and error-prone and has been removed in Python 3.5. See [bpo-13936](https://bugs.python.org/issue?@action=redirect&bpo=13936) for more information.

Other constructors:   classmethod time.fromisoformat(time_string)

Return a time corresponding to a time_string in any valid ISO 8601 format, with the following exceptions:
1. Time zone offsets may have fractional seconds.
1. The leading T, normally required in cases where there may be ambiguity between a date and a time, is not required.
1. Fractional seconds may have any number of digits (anything beyond 6 will be truncated).
1. Fractional hours and minutes are not supported.

Examples:
