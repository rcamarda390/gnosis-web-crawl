---
title: "datetime — Basic date and time types: datetime objects (cont. 12)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: datetime objects (cont. 12)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-14.md
  - by-subject/python/3/python-3-library-datetime-16.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: datetime objects (cont. 12).

## datetime objects (cont. 12)

If datetime instance d is naive, this is the same as d.timetuple() except that [tm_isdst](https://docs.python.org/3/library/time.html#time.struct_time.tm_isdst) is forced to 0 regardless of what d.dst() returns. DST is never in effect for a UTC time.

If d is aware, d is normalized to UTC time, by subtracting d.utcoffset(), and a [time.struct_time](https://docs.python.org/3/library/time.html#time.struct_time) for the normalized time is returned. tm_isdst is forced to 0. Note that an [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError) may be raised if d.year was MINYEAR or MAXYEAR and UTC adjustment spills over a year boundary.

Warning

Because naive datetime objects are treated by many datetime methods as local times, it is preferred to use aware datetimes to represent times in UTC; as a result, using datetime.utctimetuple() may give misleading results. If you have a naive datetime representing UTC, use datetime.replace(tzinfo=timezone.utc) to make it aware, at which point you can use datetime.timetuple().     datetime.toordinal()

Return the proleptic Gregorian ordinal of the date. The same as self.date().toordinal().    datetime.timestamp()

Return POSIX timestamp corresponding to the datetime instance. The return value is a [float](https://docs.python.org/3/builtins/functions.html#float) similar to that returned by [time.time()](https://docs.python.org/3/library/time.html#time.time).

Naive datetime instances are assumed to represent local time and this method relies on platform C functions to perform the conversion. Since datetime supports a wider range of values than the platform C functions on many platforms, this method may raise [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError) or [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) for times far in the past or far in the future.

For aware datetime instances, the return value is computed as:

```
(dt - datetime(1970, 1, 1, tzinfo=timezone.utc)).total_seconds()

```

Note

## datetime objects (cont. 13)

There is no method to obtain the POSIX timestamp directly from a naive datetime instance representing UTC time. If your application uses this convention and your system time zone is not set to UTC, you can obtain the POSIX timestamp by supplying tzinfo=timezone.utc:

```
timestamp = dt.replace(tzinfo=timezone.utc).timestamp()

```

or by calculating the timestamp directly:

```
timestamp = (dt - datetime(1970, 1, 1)) / timedelta(seconds=1)

```

Added in version 3.3.

Changed in version 3.6: The timestamp() method uses the fold attribute to disambiguate the times during a repeated interval.

Changed in version 3.6: This method no longer relies on the platform C mktime() function to perform conversions.     datetime.weekday()

Return the day of the week as an integer, where Monday is 0 and Sunday is 6. The same as self.date().weekday(). See also isoweekday().    datetime.isoweekday()

Return the day of the week as an integer, where Monday is 1 and Sunday is 7. The same as self.date().isoweekday(). See also weekday(), isocalendar().    datetime.isocalendar()

Return a [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) with three components: year, week and weekday. The same as self.date().isocalendar().    datetime.isoformat(sep='T', timespec='auto')

Return a string representing the date and time in ISO 8601 format:
- YYYY-MM-DDTHH:MM:SS.ffffff, if microsecond is not 0
- YYYY-MM-DDTHH:MM:SS, if microsecond is 0

If utcoffset() does not return None, a string is appended, giving the UTC offset:
- YYYY-MM-DDTHH:MM:SS.ffffff+HH:MM[:SS[.ffffff] ], if microsecond is not 0
- YYYY-MM-DDTHH:MM:SS+HH:MM[:SS[.ffffff] ], if microsecond is 0

Examples:
