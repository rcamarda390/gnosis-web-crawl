---
title: "datetime — Basic date and time types: datetime objects (cont. 6)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: datetime objects (cont. 6)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-11.md
  - by-subject/python/3/python-3-library-datetime-13.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: datetime objects (cont. 6).

## datetime objects (cont. 6)

[ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised if the date_string and format can’t be parsed by [time.strptime()](https://docs.python.org/3/library/time.html#time.strptime) or if it returns a value which isn’t a time tuple. See also strftime() and strptime() behavior and datetime.fromisoformat().

Changed in version 3.15: If format specifies a day of month (%d) without a year, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised. This is to avoid a quadrennial leap year bug in code seeking to parse only a month and day as the default year used in absence of one in the format is not a leap year. The workaround is to always include a year in your format. If parsing date_string values that do not have a year, explicitly add a year that is a leap year before parsing:

```
>>> import datetime as dt
>>> date_string = "02/29"
>>> when = dt.datetime.strptime(f"{date_string};1984", "%m/%d;%Y")  # Avoids leap year bug.
>>> when.strftime("%B %d")
'February 29'

```

Class attributes:   datetime.min

The earliest representable datetime, datetime(MINYEAR, 1, 1, tzinfo=None).    datetime.max

The latest representable datetime, datetime(MAXYEAR, 12, 31, 23, 59, 59, 999999, tzinfo=None).    datetime.resolution

The smallest possible difference between non-equal datetime objects, timedelta(microseconds=1).

Instance attributes (read-only):   datetime.year

Between MINYEAR and MAXYEAR inclusive.    datetime.month

Between 1 and 12 inclusive.    datetime.day

Between 1 and the number of days in the given month of the given year.    datetime.hour

In range(24).    datetime.minute

In range(60).    datetime.second

In range(60).    datetime.microsecond

In range(1000000).    datetime.tzinfo

## datetime objects (cont. 7)

The object passed as the tzinfo argument to the datetime constructor, or None if none was passed.    datetime.fold

In [0, 1]. Used to disambiguate wall times during a repeated interval. (A repeated interval occurs when clocks are rolled back at the end of daylight saving time or when the UTC offset for the current zone is decreased for political reasons.) The values 0 and 1 represent, respectively, the earlier and later of the two moments with the same wall time representation.

Added in version 3.6.

Supported operations:

|  Operation |   Result |
|  datetime2 = datetime1 + timedelta |   (1) |
|  datetime2 = datetime1 - timedelta |   (2) |
|  timedelta = datetime1 - datetime2 |   (3) |
|    datetime1 == datetime2  datetime1 != datetime2   |   Equality comparison. (4) |
|    datetime1 < datetime2  datetime1 > datetime2  datetime1 <= datetime2  datetime1 >= datetime2   |   Order comparison. (5) |
1. datetime2 is a duration of timedelta removed from datetime1, moving forward in time if timedelta.days > 0, or backward if timedelta.days < 0. The result has the same tzinfo attribute as the input datetime, and datetime2 - datetime1 == timedelta after. [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError) is raised if datetime2.year would be smaller than MINYEAR or larger than MAXYEAR. Note that no time zone adjustments are done even if the input is an aware object.
1. Computes the datetime2 such that datetime2 + timedelta == datetime1. As for addition, the result has the same tzinfo attribute as the input datetime, and no time zone adjustments are done even if the input is aware.
1. Subtraction of a datetime from a datetime is defined only if both operands are naive, or if both are aware. If one is aware and the other is naive, [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError) is raised.
