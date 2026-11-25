---
title: "datetime — Basic date and time types: Examples of usage: timedelta"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: Examples of usage: timedelta."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-4.md
  - by-subject/python/3/python-3-library-datetime-6.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: Examples of usage: timedelta.

## Examples of usage: timedelta

An additional example of normalization:

```
>>> # Components of another_year add up to exactly 365 days
>>> import datetime as dt
>>> year = dt.timedelta(days=365)
>>> another_year = dt.timedelta(weeks=40, days=84, hours=23,
...                             minutes=50, seconds=600)
>>> year == another_year
True
>>> year.total_seconds()
31536000.0

```

Examples of timedelta arithmetic:

```
>>> import datetime as dt
>>> year = dt.timedelta(days=365)
>>> ten_years = 10 * year
>>> ten_years
datetime.timedelta(days=3650)
>>> ten_years.days // 365
10
>>> nine_years = ten_years - year
>>> nine_years
datetime.timedelta(days=3285)
>>> three_years = nine_years // 3
>>> three_years, three_years.days // 365
(datetime.timedelta(days=1095), 3)

```

## date objects

A date object represents a date (year, month and day) in an idealized calendar, the current Gregorian calendar indefinitely extended in both directions.

January 1 of year 1 is called day number 1, January 2 of year 1 is called day number 2, and so on.    class datetime.date(year, month, day)

All arguments are required. Arguments must be integers, in the following ranges:
- MINYEAR <= year <= MAXYEAR
- 1 <= month <= 12
- 1 <= day <= number of days in the given month and year

If an argument outside those ranges is given, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised.

Other constructors, all class methods:   classmethod date.today()

Return the current local date.

This is equivalent to date.fromtimestamp(time.time()).    classmethod date.fromtimestamp(timestamp)

Return the local date corresponding to the POSIX timestamp, such as is returned by [time.time()](https://docs.python.org/3/library/time.html#time.time).

This may raise [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError), if the timestamp is out of the range of values supported by the platform C localtime() function, and [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) on localtime() failure. It’s common for this to be restricted to years from 1970 through 2038. Note that on non-POSIX systems that include leap seconds in their notion of a timestamp, leap seconds are ignored by fromtimestamp().

Changed in version 3.3: Raise [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError) instead of [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) if the timestamp is out of the range of values supported by the platform C localtime() function. Raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) instead of ValueError on localtime() failure.

Changed in version 3.15: Accepts any real number as timestamp, not only integer or float.     classmethod date.fromordinal(ordinal)

Return the date corresponding to the proleptic Gregorian ordinal, where January 1 of year 1 has ordinal 1.
