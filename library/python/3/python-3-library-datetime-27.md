---
title: "datetime — Basic date and time types: strftime() and strptime() format codes (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: strftime() and strptime() format codes (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-26.md
  - by-subject/python/3/python-3-library-datetime-28.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: strftime() and strptime() format codes (cont. 3).

## strftime() and strptime() format codes (cont. 3)

|  Directive |   Meaning |   Example |   Notes |
|  %a |   Weekday as locale’s abbreviated name. |     Sun, Mon, …, Sat (en_US);  So, Mo, …, Sa (de_DE)   |   (1) |
|  %z |   UTC offset in the form ±HHMM[SS[.ffffff] ] (empty string if the object is naive). |   (empty), +0000, -0400, +1030, +063415, -030712.345216 |   (6) |
|  %Z |   Time zone name (empty string if the object is naive). |   (empty), UTC, GMT |   (6) |
|  %% |   A literal '%' character. |   % |   |

The ISO 8601 year and ISO 8601 week directives are not interchangeable with the year and week number directives above. Calling strptime() with incomplete or ambiguous ISO 8601 directives will raise a [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError).

Several additional directives not required by the C11 standard are included for convenience.

|  Directive |   Meaning |   Example |   Notes |
|  %f |   Microsecond as a decimal number, zero-padded to 6 digits. |   000000, 000001, …, 999999 |   (5) |
|  %:z |   UTC offset in the form ±HH:MM[:SS[.ffffff] ] (empty string if the object is naive). |   (empty), +00:00, -04:00, +10:30, +06:34:15, -03:07:12.345216 |   (6) |

The full set of format codes supported varies across platforms, because Python calls the platform C library’s strftime() function, and platform variations are common. To see the full set of format codes supported on your platform, consult the [strftime(3)](https://manpages.debian.org/strftime(3)) documentation. There are also differences between platforms in handling of unsupported format specifiers.

Added in version 3.6: %G, %u and %V were added.

Added in version 3.12: %:z was added for strftime().

Added in version 3.15: %D, %F, %n, %t, and %:z were added for strptime().

## Technical detail

Broadly speaking, d.strftime(fmt) acts like the [time](https://docs.python.org/3/library/time.html#module-time) module’s time.strftime(fmt, d.timetuple()) although not all objects support a timetuple() method.

For the datetime.strptime() and date.strptime() class methods, the default value is 1900-01-01T00:00:00.000: any components not specified in the format string will be pulled from the default value.

Note

Format strings without separators can be ambiguous for parsing. For example, with %Y%m%d, the string 2026111 may be parsed either as 2026-11-01 or as 2026-01-11. Use separators to ensure the input is parsed as intended.

Note

When used to parse partial dates lacking a year, datetime.strptime() and date.strptime() will raise when encountering February 29 because the default year of 1900 is not a leap year. Always add a default leap year to partial date strings before parsing.

Note

If a strptime() format string contains more than one directive for the same field, for example both %Y and %y, every directive must still match the input, but only the value of the last one is used. For example, parsing 200099 with %Y%y gives the year 1999. Repeating the same directive, like %Y%Y, raises an error.

```
>>> import datetime as dt
>>> value = "2/29"
>>> dt.datetime.strptime(value, "%m/%d")
Traceback (most recent call last):
...
ValueError: day 29 must be in range 1..28 for month 2 in year 1900
>>> dt.datetime.strptime(f"1904 {value}", "%Y %m/%d")
datetime.datetime(1904, 2, 29, 0, 0)

```

Using datetime.strptime(date_string, format) is equivalent to:

```
datetime(*(time.strptime(date_string, format)[0:6]))

```

except when the format includes sub-second components or time zone offset information, which are supported in datetime.strptime but are discarded by time.strptime.
