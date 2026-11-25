---
title: "datetime — Basic date and time types: datetime objects (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: datetime objects (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-9.md
  - by-subject/python/3/python-3-library-datetime-11.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: datetime objects (cont. 2).

## datetime objects (cont. 2)

fromtimestamp() may raise [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError), if the timestamp is out of the range of values supported by the platform C localtime() or gmtime() functions, and [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) on localtime() or gmtime() failure. It’s common for this to be restricted to years in 1970 through 2038. Note that on non-POSIX systems that include leap seconds in their notion of a timestamp, leap seconds are ignored by fromtimestamp(), and then it’s possible to have two timestamps differing by a second that yield identical datetime objects. This method is preferred over utcfromtimestamp().

Changed in version 3.3: Raise [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError) instead of [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) if the timestamp is out of the range of values supported by the platform C localtime() or gmtime() functions. Raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) instead of ValueError on localtime() or gmtime() failure.

Changed in version 3.6: fromtimestamp() may return instances with fold set to 1.

Changed in version 3.15: Accepts any real number as timestamp, not only integer or float.     classmethod datetime.utcfromtimestamp(timestamp)

Return the UTC datetime corresponding to the POSIX timestamp, with tzinfo None. (The resulting object is naive.)

This may raise [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError), if the timestamp is out of the range of values supported by the platform C gmtime() function, and [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) on gmtime() failure. It’s common for this to be restricted to years in 1970 through 2038.

To get an aware datetime object, call fromtimestamp():

```
datetime.fromtimestamp(timestamp, timezone.utc)

```

## datetime objects (cont. 3)

On the POSIX compliant platforms, it is equivalent to the following expression:

```
datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(seconds=timestamp)

```

except the latter formula always supports the full years range: between MINYEAR and MAXYEAR inclusive.

Warning

Because naive datetime objects are treated by many datetime methods as local times, it is preferred to use aware datetimes to represent times in UTC. As such, the recommended way to create an object representing a specific timestamp in UTC is by calling datetime.fromtimestamp(timestamp, tz=timezone.utc).

Changed in version 3.3: Raise [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError) instead of [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) if the timestamp is out of the range of values supported by the platform C gmtime() function. Raise [OSError](https://docs.python.org/3/builtins/exceptions.html#OSError) instead of ValueError on gmtime() failure.

Changed in version 3.15: Accepts any real number as timestamp, not only integer or float.

Deprecated since version 3.12: Use datetime.fromtimestamp() with UTC instead.     classmethod datetime.fromordinal(ordinal)

Return the datetime corresponding to the proleptic Gregorian ordinal, where January 1 of year 1 has ordinal 1. [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) is raised unless 1 <= ordinal <= datetime.max.toordinal(). The hour, minute, second and microsecond of the result are all 0, and tzinfo is None.    classmethod datetime.combine(date, time, tzinfo=time.tzinfo)
