---
title: "datetime — Basic date and time types: Technical detail (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: Technical detail (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-28.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: Technical detail (cont. 3).

## Technical detail (cont. 3)

When used with strftime(), behaves exactly as %z, except that a colon separator is added between hours, minutes and seconds.

When used with strptime(), the UTC offset is required to have a colon as a separator between hours, minutes and seconds. For example, '+01:00:00' (but not '+010000') will be parsed as an offset of one hour. In addition, providing 'Z' is identical to '+00:00'.  %Z

In strftime(), %Z is replaced by an empty string if tzname() returns None; otherwise %Z is replaced by the returned value, which must be a string.

strptime() only accepts certain values for %Z:
  1. any value in time.tzname for your machine’s locale
  1. the hard-coded values UTC and GMT

So someone living in Japan may have JST, UTC, and GMT as valid values, but probably not EST. It will raise ValueError for invalid values.

## Technical detail (cont. 4)

Changed in version 3.2: When the %z directive is provided to the strptime() method, an aware datetime object will be produced. The tzinfo of the result will be set to a timezone instance.
1. When used with the strptime() method, %U and %W are only used in calculations when the day of the week and the calendar year (%Y) are specified.
1. Similar to %U and %W, %V is only used in calculations when the day of the week and the ISO year (%G) are specified in a strptime() format string. Also note that %G and %Y are not interchangeable.
1. When used with the strptime() method, the leading zero is optional for formats %d, %m, %H, %I, %M, %S, %j, %U, %W, and %V. Format %y does require a leading zero.
1. When parsing a month and day using strptime(), always include a year in the format. If the value you need to parse lacks a year, append an explicit dummy leap year. Otherwise your code will raise an exception when it encounters leap day because the default year used by the parser (1900) is not a leap year. Users run into that bug every leap year.

```
>>> month_day = "02/29"
>>> dt.datetime.strptime(f"{month_day};1984", "%m/%d;%Y")  # No leap year bug.
datetime.datetime(1984, 2, 29, 0, 0)

```

Changed in version 3.15: Using %d without a year now raises [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).

Deprecated since version 3.15, will be removed in version 3.17: strptime() calls using a format string containing %e without a year now emit a [DeprecationWarning](https://docs.python.org/3/builtins/exceptions.html#DeprecationWarning).

Footnotes    [1]

If, that is, we ignore the effects of relativity.    [2]

## Technical detail (cont. 5)

This matches the definition of the “proleptic Gregorian” calendar in Dershowitz and Reingold’s book Calendrical Calculations, where it’s the base calendar for all computations. See the book for algorithms for converting between proleptic Gregorian ordinals and many other calendar systems.    [3]

See R. H. van Gent’s [guide to the mathematics of the ISO 8601 calendar](https://web.archive.org/web/20220531051136/https://webspace.science.uu.nl/~gent0113/calendar/isocalendar.htm) for a good explanation.
