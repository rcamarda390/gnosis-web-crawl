---
title: "datetime — Basic date and time types: timezone objects"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: timezone objects."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-24.md
  - by-subject/python/3/python-3-library-datetime-26.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: timezone objects.

## timezone objects

The timezone class is a subclass of tzinfo, each instance of which represents a time zone defined by a fixed offset from UTC.

Objects of this class cannot be used to represent time zone information in the locations where different offsets are used in different days of the year or where historical changes have been made to civil time.   class datetime.timezone(offset[, name])

The offset argument must be specified as a timedelta object representing the difference between the local time and UTC. It must be strictly between -timedelta(hours=24) and timedelta(hours=24), otherwise [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised.

The name argument is optional. If specified it must be a string that will be used as the value returned by the datetime.tzname() method.

Added in version 3.2.

Changed in version 3.7: The UTC offset is not restricted to a whole number of minutes.     timezone.utcoffset(dt)

Return the fixed value specified when the timezone instance is constructed.

The dt argument is ignored. The return value is a timedelta instance equal to the difference between the local time and UTC.

Changed in version 3.7: The UTC offset is not restricted to a whole number of minutes.     timezone.tzname(dt)

Return the fixed value specified when the timezone instance is constructed.

If name is not provided in the constructor, the name returned by tzname(dt) is generated from the value of the offset as follows. If offset is timedelta(0), the name is “UTC”, otherwise it is a string in the format UTC±HH:MM, where ± is the sign of offset, HH and MM are two digits of offset.hours and offset.minutes respectively.

Changed in version 3.6: Name generated from offset=timedelta(0) is now plain 'UTC', not 'UTC+00:00'.     timezone.dst(dt)

Always returns None.    timezone.fromutc(dt)

## timezone objects (cont. 1)

Return dt + offset. The dt argument must be an aware datetime instance, with tzinfo set to self.

Class attributes:   timezone.utc

The UTC time zone, timezone(timedelta(0)).

## strftime() and strptime() behavior

date, datetime, and time objects all support a strftime(format) method, to create a string representing the time under the control of an explicit format string.

Conversely, the date.strptime(), datetime.strptime() and [time.strptime()](https://docs.python.org/3/library/time.html#time.strptime) class methods create an object from a string representing the time and a corresponding format string.

The table below provides a high-level comparison of strftime() versus strptime():

|  |   strftime |   strptime |
|  Usage |   Convert object to a string according to a given format |   Parse a string into an object given a corresponding format |
|  Type of method |   Instance method |   Class method |
|  Signature |   strftime(format) |   strptime(date_string, format) |

## strftime() and strptime() format codes

These methods accept format codes that can be used to parse and format dates:

```
>>> import datetime as dt
>>> dt.datetime.strptime('31/01/22 23:59:59.999999',
...                      '%d/%m/%y %H:%M:%S.%f')
datetime.datetime(2022, 1, 31, 23, 59, 59, 999999)
>>> _.strftime('%a %d %b %Y, %I:%M%p')
'Mon 31 Jan 2022, 11:59PM'

```

The following is a list of all the format codes that the 2011 C standard requires, and these work on all supported platforms.
