---
title: "datetime — Basic date and time types"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types."
relates_to:
  - by-subject/python/3/python-3-library-datetime-2.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types.

Source code: [Lib/datetime.py](https://github.com/python/cpython/tree/3.15/Lib/datetime.py)

The datetime module supplies classes for manipulating dates and times.

While date and time arithmetic is supported, the focus of the implementation is on efficient attribute extraction for output formatting and manipulation.

Tip

Skip to the format codes.

See also  Module [calendar](https://docs.python.org/3/library/calendar.html#module-calendar)

General calendar related functions.  Module [time](https://docs.python.org/3/library/time.html#module-time)

Time access and conversions.  Module [zoneinfo](by-subject/python/3/python-3-library-zoneinfo.md)

Concrete time zones representing the IANA time zone database.  Package [dateutil](https://dateutil.readthedocs.io/en/stable/)

Third-party library with expanded time zone and parsing support.  Package [DateType](https://pypi.org/project/DateType/)

Third-party library that introduces distinct static types to for example, allow [static type checkers](https://docs.python.org/3/glossary.html#term-static-type-checker) to differentiate between naive and aware datetimes.

## Aware and naive objects

Date and time objects may be categorized as “aware” or “naive” depending on whether or not they include time zone information.

With sufficient knowledge of applicable algorithmic and political time adjustments, such as time zone and daylight saving time information, an aware object can locate itself relative to other aware objects. An aware object represents a specific moment in time that is not open to interpretation.

A naive object does not contain enough information to unambiguously locate itself relative to other date/time objects. Whether a naive object represents Coordinated Universal Time (UTC), local time, or time in some other time zone is purely up to the program, just like it is up to the program whether a particular number represents metres, miles, or mass. Naive objects are easy to understand and to work with, at the cost of ignoring some aspects of reality.

For applications requiring aware objects, datetime and time objects have an optional time zone information attribute, tzinfo, that can be set to an instance of a subclass of the abstract tzinfo class. These tzinfo objects capture information about the offset from UTC time, the time zone name, and whether daylight saving time is in effect.

Only one concrete tzinfo class, the timezone class, is supplied by the datetime module. The timezone class can represent simple time zones with fixed offsets from UTC, such as UTC itself or North American EST and EDT time zones. Supporting time zones at deeper levels of detail is up to the application. The rules for time adjustment across the world are more political than rational, change frequently, and there is no standard suitable for every application aside from UTC.

## Constants

The datetime module exports the following constants:   datetime.MINYEAR

The smallest year number allowed in a date or datetime object. MINYEAR is 1.    datetime.MAXYEAR

The largest year number allowed in a date or datetime object. MAXYEAR is 9999.    datetime.UTC

Alias for the UTC time zone singleton datetime.timezone.utc.

Added in version 3.11.
