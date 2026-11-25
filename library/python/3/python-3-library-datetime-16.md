---
title: "datetime — Basic date and time types: datetime objects (cont. 14)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: datetime objects (cont. 14)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-15.md
  - by-subject/python/3/python-3-library-datetime-17.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: datetime objects (cont. 14).

## datetime objects (cont. 14)

```
>>> import datetime as dt
>>> dt.datetime(2019, 5, 18, 15, 17, 8, 132263).isoformat()
'2019-05-18T15:17:08.132263'
>>> dt.datetime(2019, 5, 18, 15, 17, tzinfo=dt.timezone.utc).isoformat()
'2019-05-18T15:17:00+00:00'

```

The optional argument sep (default 'T') is a one-character separator, placed between the date and time portions of the result. For example:

```
>>> import datetime as dt
>>> class TZ(dt.tzinfo):
...     """A time zone with an arbitrary, constant -06:39 offset."""
...     def utcoffset(self, when):
...         return dt.timedelta(hours=-6, minutes=-39)
...
>>> dt.datetime(2002, 12, 25, tzinfo=TZ()).isoformat(' ')
'2002-12-25 00:00:00-06:39'
>>> dt.datetime(2009, 11, 27, microsecond=100, tzinfo=TZ()).isoformat()
'2009-11-27T00:00:00.000100-06:39'

```

The optional argument timespec specifies the number of additional components of the time to include (the default is 'auto'). It can be one of the following:
- 'auto': Same as 'seconds' if microsecond is 0, same as 'microseconds' otherwise.
- 'hours': Include the hour in the two-digit HH format.
- 'minutes': Include hour and minute in HH:MM format.
- 'seconds': Include hour, minute, and second in HH:MM:SS format.
- 'milliseconds': Include full time, but truncate fractional second part to milliseconds. HH:MM:SS.sss format.
- 'microseconds': Include full time in HH:MM:SS.ffffff format.

Note

Excluded time components are truncated, not rounded.

[ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) will be raised on an invalid timespec argument:

```
>>> import datetime as dt
>>> dt.datetime.now().isoformat(timespec='minutes')
'2002-12-25T00:00'
>>> my_datetime = dt.datetime(2015, 1, 1, 12, 30, 59, 0)
>>> my_datetime.isoformat(timespec='microseconds')
'2015-01-01T12:30:59.000000'

```

## datetime objects (cont. 15)

Changed in version 3.6: Added the timespec parameter.     datetime.__str__()

For a datetime instance d, str(d) is equivalent to d.isoformat(' ').    datetime.ctime()

Return a string representing the date and time:

```
>>> import datetime as dt
>>> dt.datetime(2002, 12, 4, 20, 30, 40).ctime()
'Wed Dec  4 20:30:40 2002'

```

The output string will not include time zone information, regardless of whether the input is aware or naive.

d.ctime() is equivalent to:

```
time.ctime(time.mktime(d.timetuple()))

```

on platforms where the native C ctime() function (which [time.ctime()](https://docs.python.org/3/library/time.html#time.ctime) invokes, but which datetime.ctime() does not invoke) conforms to the C standard.    datetime.strftime(format)

Return a string representing the date and time, controlled by an explicit format string. See also strftime() and strptime() behavior and datetime.isoformat().    datetime.__format__(format)

Same as datetime.strftime(). This makes it possible to specify a format string for a datetime object in [formatted string literals](https://docs.python.org/3/reference/lexical_analysis.html#f-strings) and when using [str.format()](https://docs.python.org/3/builtins/stdtypes.html#str.format). See also strftime() and strptime() behavior and datetime.isoformat().
