---
title: "datetime — Basic date and time types: time objects (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: time objects (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-18.md
  - by-subject/python/3/python-3-library-datetime-20.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: time objects (cont. 2).

## time objects (cont. 2)

```
>>> import datetime as dt
>>> dt.time.fromisoformat('04:23:01')
datetime.time(4, 23, 1)
>>> dt.time.fromisoformat('T04:23:01')
datetime.time(4, 23, 1)
>>> dt.time.fromisoformat('T042301')
datetime.time(4, 23, 1)
>>> dt.time.fromisoformat('04:23:01.000384')
datetime.time(4, 23, 1, 384)
>>> dt.time.fromisoformat('04:23:01,000384')
datetime.time(4, 23, 1, 384)
>>> dt.time.fromisoformat('04:23:01+04:00')
datetime.time(4, 23, 1, tzinfo=datetime.timezone(datetime.timedelta(seconds=14400)))
>>> dt.time.fromisoformat('04:23:01Z')
datetime.time(4, 23, 1, tzinfo=datetime.timezone.utc)
>>> dt.time.fromisoformat('04:23:01+00:00')
datetime.time(4, 23, 1, tzinfo=datetime.timezone.utc)

```

Added in version 3.7.

Changed in version 3.11: Previously, this method only supported formats that could be emitted by time.isoformat().     classmethod time.strptime(date_string, format)

Return a time corresponding to date_string, parsed according to format.

If format does not contain microseconds or timezone information, this is equivalent to:

```
time(*(time.strptime(date_string, format)[3:6]))

```

[ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised if the date_string and format cannot be parsed by time.strptime() or if it returns a value which is not a time tuple. See also strftime() and strptime() behavior and time.fromisoformat().

Added in version 3.14.

Instance methods:   time.replace(hour=self.hour, minute=self.minute, second=self.second, microsecond=self.microsecond, tzinfo=self.tzinfo, *, fold=0)

Return a new time with the same values, but with specified parameters updated. Note that tzinfo=None can be specified to create a naive time from an aware time, without conversion of the time data.

time objects are also supported by generic function [copy.replace()](https://docs.python.org/3/library/copy.html#copy.replace).

## time objects (cont. 3)

Changed in version 3.6: Added the fold parameter.     time.isoformat(timespec='auto')

Return a string representing the time in ISO 8601 format, one of:
- HH:MM:SS.ffffff, if microsecond is not 0
- HH:MM:SS, if microsecond is 0
- HH:MM:SS.ffffff+HH:MM[:SS[.ffffff] ], if utcoffset() does not return None
- HH:MM:SS+HH:MM[:SS[.ffffff] ], if microsecond is 0 and utcoffset() does not return None

The optional argument timespec specifies the number of additional components of the time to include (the default is 'auto'). It can be one of the following:
- 'auto': Same as 'seconds' if microsecond is 0, same as 'microseconds' otherwise.
- 'hours': Include the hour in the two-digit HH format.
- 'minutes': Include hour and minute in HH:MM format.
- 'seconds': Include hour, minute, and second in HH:MM:SS format.
- 'milliseconds': Include full time, but truncate fractional second part to milliseconds. HH:MM:SS.sss format.
- 'microseconds': Include full time in HH:MM:SS.ffffff format.

Note

Excluded time components are truncated, not rounded.

[ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) will be raised on an invalid timespec argument.

Example:

```
>>> import datetime as dt
>>> dt.time(hour=12, minute=34, second=56, microsecond=123456).isoformat(timespec='minutes')
'12:34'
>>> my_time = dt.time(hour=12, minute=34, second=56, microsecond=0)
>>> my_time.isoformat(timespec='microseconds')
'12:34:56.000000'
>>> my_time.isoformat(timespec='auto')
'12:34:56'

```

Changed in version 3.6: Added the timespec parameter.     time.__str__()

For a time t, str(t) is equivalent to t.isoformat().    time.strftime(format)
