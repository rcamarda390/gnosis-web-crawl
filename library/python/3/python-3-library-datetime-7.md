---
title: "datetime — Basic date and time types: date objects (cont. 3)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/datetime.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use datetime — Basic date and time types: date objects (cont. 3)."
relates_to:
  - by-subject/python/3/python-3-library-datetime.md
  - by-subject/python/3/python-3-library-datetime-6.md
  - by-subject/python/3/python-3-library-datetime-8.md
---

# datetime — Basic date and time types

> Source: https://docs.python.org/3/library/datetime.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use datetime — Basic date and time types: date objects (cont. 3).

## date objects (cont. 3)

Notes:
1. date2 is moved forward in time if timedelta.days > 0, or backward if timedelta.days < 0. Afterward date2 - date1 == timedelta.days. timedelta.seconds and timedelta.microseconds are ignored. [OverflowError](https://docs.python.org/3/builtins/exceptions.html#OverflowError) is raised if date2.year would be smaller than MINYEAR or larger than MAXYEAR.
1. timedelta.seconds and timedelta.microseconds are ignored.
1. This is exact, and cannot overflow. timedelta.seconds and timedelta.microseconds are 0, and date2 + timedelta == date1 after.
1. date objects are equal if they represent the same date.

date objects that are not also datetime instances are never equal to datetime objects, even if they represent the same date.
1. date1 is considered less than date2 when date1 precedes date2 in time. In other words, date1 < date2 if and only if date1.toordinal() < date2.toordinal().

Order comparison between a date object that is not also a datetime instance and a datetime object raises [TypeError](https://docs.python.org/3/builtins/exceptions.html#TypeError).

Changed in version 3.13: Comparison between datetime object and an instance of the date subclass that is not a datetime subclass no longer converts the latter to date, ignoring the time part and the time zone. The default behavior can be changed by overriding the special comparison methods in subclasses.

In Boolean contexts, all date objects are considered to be true.

Instance methods:   date.replace(year=self.year, month=self.month, day=self.day)

Return a new date object with the same values, but with specified parameters updated.

Example:

```
>>> import datetime as dt
>>> d = dt.date(2002, 12, 31)
>>> d.replace(day=26)
datetime.date(2002, 12, 26)

```

## date objects (cont. 4)

The generic function [copy.replace()](https://docs.python.org/3/library/copy.html#copy.replace) also supports date objects.    date.timetuple()

Return a [time.struct_time](https://docs.python.org/3/library/time.html#time.struct_time) such as returned by [time.localtime()](https://docs.python.org/3/library/time.html#time.localtime).

The hours, minutes and seconds are 0, and the DST flag is -1.

d.timetuple() is equivalent to:

```
time.struct_time((d.year, d.month, d.day, 0, 0, 0, d.weekday(), yday, -1))

```

where yday = d.toordinal() - date(d.year, 1, 1).toordinal() + 1 is the day number within the current year starting with 1 for January 1st.    date.toordinal()

Return the proleptic Gregorian ordinal of the date, where January 1 of year 1 has ordinal 1. For any date object d, date.fromordinal(d.toordinal()) == d.    date.weekday()

Return the day of the week as an integer, where Monday is 0 and Sunday is 6. For example, date(2002, 12, 4).weekday() == 2, a Wednesday. See also isoweekday().    date.isoweekday()

Return the day of the week as an integer, where Monday is 1 and Sunday is 7. For example, date(2002, 12, 4).isoweekday() == 3, a Wednesday. See also weekday(), isocalendar().    date.isocalendar()

Return a [named tuple](https://docs.python.org/3/glossary.html#term-named-tuple) object with three components: year, week and weekday.

The ISO calendar is a widely used variant of the Gregorian calendar.

The ISO year consists of 52 or 53 full weeks, and where a week starts on a Monday and ends on a Sunday. The first week of an ISO year is the first (Gregorian) calendar week of a year containing a Thursday. This is called week number 1, and the ISO year of that Thursday is the same as its Gregorian year.

For example, 2004 begins on a Thursday, so the first week of ISO year 2004 begins on Monday, 29 Dec 2003 and ends on Sunday, 4 Jan 2004:
