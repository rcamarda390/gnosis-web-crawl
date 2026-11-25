---
title: "datetime — Basic date and time types: date objects (cont. 1)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: date objects (cont. 1)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-5.md
  - by-subject/python/3/python-3-library-datetime-7.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: date objects (cont. 1).

## date objects (cont. 1)

[ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised unless 1 <= ordinal <= date.max.toordinal(). For any date d, date.fromordinal(d.toordinal()) == d.    classmethod date.fromisoformat(date_string)

Return a date corresponding to a date_string given in any valid ISO 8601 format, with the following exceptions:
1. Reduced precision dates are not currently supported (YYYY-MM, YYYY).
1. Extended date representations are not currently supported (±YYYYYY-MM-DD).
1. Ordinal dates are not currently supported (YYYY-OOO).

Examples:

```
>>> import datetime as dt
>>> dt.date.fromisoformat('2019-12-04')
datetime.date(2019, 12, 4)
>>> dt.date.fromisoformat('20191204')
datetime.date(2019, 12, 4)
>>> dt.date.fromisoformat('2021-W01-1')
datetime.date(2021, 1, 4)

```

Added in version 3.7.

Changed in version 3.11: Previously, this method only supported the format YYYY-MM-DD.     classmethod date.fromisocalendar(year, week, day)

Return a date corresponding to the ISO calendar date specified by year, week and day. This is the inverse of the function date.isocalendar().

Added in version 3.8.     classmethod date.strptime(date_string, format)

Return a date corresponding to date_string, parsed according to format. This is equivalent to:

```
date(*(time.strptime(date_string, format)[0:3]))

```

[ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised if the date_string and format can’t be parsed by [time.strptime()](https://docs.python.org/3/library/time.html#time.strptime) or if it returns a value which isn’t a time tuple. See also strftime() and strptime() behavior and date.fromisoformat().

Note

## date objects (cont. 2)

If format specifies a day of month (%d) without a year, [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised. This is to avoid a quadrennial leap year bug in code seeking to parse only a month and day as the default year used in absence of one in the format is not a leap year. The workaround is to always include a year in your format. If parsing date_string values that do not have a year, explicitly add a year that is a leap year before parsing:

```
>>> import datetime as dt
>>> date_string = "02/29"
>>> when = dt.date.strptime(f"{date_string};1984", "%m/%d;%Y")  # Avoids leap year bug.
>>> when.strftime("%B %d")
'February 29'

```

Added in version 3.14.

Class attributes:   date.min

The earliest representable date, date(MINYEAR, 1, 1).    date.max

The latest representable date, date(MAXYEAR, 12, 31).    date.resolution

The smallest possible difference between non-equal date objects, timedelta(days=1).

Instance attributes (read-only):   date.year

Between MINYEAR and MAXYEAR inclusive.    date.month

Between 1 and 12 inclusive.    date.day

Between 1 and the number of days in the given month of the given year.

Supported operations:

|  Operation |   Result |
|  date2 = date1 + timedelta |   date2 will be timedelta.days days after date1. (1) |
|  date2 = date1 - timedelta |   Computes date2 such that date2 + timedelta == date1. (2) |
|  timedelta = date1 - date2 |   (3) |
|    date1 == date2  date1 != date2   |   Equality comparison. (4) |
|    date1 < date2  date1 > date2  date1 <= date2  date1 >= date2   |   Order comparison. (5) |
