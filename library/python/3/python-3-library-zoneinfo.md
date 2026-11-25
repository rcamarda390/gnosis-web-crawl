---
title: "zoneinfo — IANA time zone support"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/zoneinfo.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use zoneinfo — IANA time zone support."
relates_to:
  - by-subject/python/3/python-3-library-zoneinfo-2.md
---

# zoneinfo — IANA time zone support

> Source: https://docs.python.org/3/library/zoneinfo.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use zoneinfo — IANA time zone support.

Added in version 3.9.

Source code: [Lib/zoneinfo](https://github.com/python/cpython/tree/3.15/Lib/zoneinfo)

The zoneinfo module provides a concrete time zone implementation to support the IANA time zone database as originally specified in [PEP 615](https://peps.python.org/pep-0615/). By default, zoneinfo uses the system’s time zone data if available; if no system time zone data is available, the library will fall back to using the first-party [tzdata](https://pypi.org/project/tzdata/) package available on PyPI.

See also  Module: [datetime](by-subject/python/3/python-3-library-datetime.md)

Provides the [time](by-subject/python/3/python-3-library-datetime.md) and [datetime](by-subject/python/3/python-3-library-datetime.md) types with which the ZoneInfo class is designed to be used.  Package [tzdata](https://pypi.org/project/tzdata/)

First-party package maintained by the CPython core developers to supply time zone data via PyPI.

[Availability](https://docs.python.org/3/library/intro.html#availability): not WASI.

This module does not work or is not available on WebAssembly. See [WebAssembly platforms](https://docs.python.org/3/library/intro.html#wasm-availability) for more information.

## Using ZoneInfo

ZoneInfo is a concrete implementation of the [datetime.tzinfo](by-subject/python/3/python-3-library-datetime.md) abstract base class, and is intended to be attached to tzinfo, either via the constructor, the [datetime.replace](by-subject/python/3/python-3-library-datetime.md) method or [datetime.astimezone](by-subject/python/3/python-3-library-datetime.md):

```
>>> from zoneinfo import ZoneInfo
>>> import datetime as dt

>>> when = dt.datetime(2020, 10, 31, 12, tzinfo=ZoneInfo("America/Los_Angeles"))
>>> print(when)
2020-10-31 12:00:00-07:00

>>> when.tzname()
'PDT'

```

Datetimes constructed in this way are compatible with datetime arithmetic and handle daylight saving time transitions with no further intervention:

```
>>> when_add = when + dt.timedelta(days=1)

>>> print(when_add)
2020-11-01 12:00:00-08:00

>>> when_add.tzname()
'PST'

```

These time zones also support the [fold](by-subject/python/3/python-3-library-datetime.md) attribute introduced in [PEP 495](https://peps.python.org/pep-0495/). During offset transitions which induce ambiguous times (such as a daylight saving time to standard time transition), the offset from before the transition is used when fold=0, and the offset after the transition is used when fold=1, for example:

```
>>> when = dt.datetime(2020, 11, 1, 1, tzinfo=ZoneInfo("America/Los_Angeles"))
>>> print(when)
2020-11-01 01:00:00-07:00

>>> print(when.replace(fold=1))
2020-11-01 01:00:00-08:00

```

When converting from another time zone, the fold will be set to the correct value:

```
>>> LOS_ANGELES = ZoneInfo("America/Los_Angeles")
>>> when_utc = dt.datetime(2020, 11, 1, 8, tzinfo=dt.timezone.utc)

>>> # Before the PDT -> PST transition
>>> print(when_utc.astimezone(LOS_ANGELES))
2020-11-01 01:00:00-07:00

>>> # After the PDT -> PST transition
>>> print((when_utc + dt.timedelta(hours=1)).astimezone(LOS_ANGELES))
2020-11-01 01:00:00-08:00

```

## Data sources

The zoneinfo module does not directly provide time zone data, and instead pulls time zone information from the system time zone database or the first-party PyPI package [tzdata](https://pypi.org/project/tzdata/), if available. Some systems, including notably Windows systems, do not have an IANA database available, and so for projects targeting cross-platform compatibility that require time zone data, it is recommended to declare a dependency on tzdata. If neither system data nor tzdata are available, all calls to ZoneInfo will raise ZoneInfoNotFoundError.
