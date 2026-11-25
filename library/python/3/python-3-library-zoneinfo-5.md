---
title: "zoneinfo — IANA time zone support: Functions   zoneinfo.available_timezones()"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/zoneinfo.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use zoneinfo — IANA time zone support: Functions   zoneinfo.available_timezones()."
relates_to:
  - by-subject/python/3/python-3-library-zoneinfo.md
  - by-subject/python/3/python-3-library-zoneinfo-4.md
---

# zoneinfo — IANA time zone support

> Source: https://docs.python.org/3/library/zoneinfo.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use zoneinfo — IANA time zone support: Functions   zoneinfo.available_timezones().

## Functions   zoneinfo.available_timezones()

Get a set containing all the valid keys for IANA time zones available anywhere on the time zone path. This is recalculated on every call to the function.

This function only includes canonical zone names and does not include “special” zones such as those under the posix/ and right/ directories, the posixrules or the localtime zone.

Caution

This function may open a large number of files, as the best way to determine if a file on the time zone path is a valid time zone is to read the “magic string” at the beginning.

Note

These values are not designed to be exposed to end-users; for user facing elements, applications should use something like CLDR (the Unicode Common Locale Data Repository) to get more user-friendly strings. See also the cautionary note on ZoneInfo.key.     zoneinfo.reset_tzpath(to=None)

Sets or resets the time zone search path (TZPATH) for the module. When called with no arguments, TZPATH is set to the default value.

Calling reset_tzpath will not invalidate the ZoneInfo cache, and so calls to the primary ZoneInfo constructor will only use the new TZPATH in the case of a cache miss.

The to parameter must be a [sequence](https://docs.python.org/3/glossary.html#term-sequence) of strings or [os.PathLike](by-subject/python/3/python-3-library-os.md) and not a string, all of which must be absolute paths. [ValueError](https://docs.python.org/3/builtins/exceptions.html#ValueError) will be raised if something other than an absolute path is passed.

## Globals   zoneinfo.TZPATH

A read-only sequence representing the time zone search path – when constructing a ZoneInfo from a key, the key is joined to each entry in the TZPATH, and the first file found is used.

TZPATH may contain only absolute paths, never relative paths, regardless of how it is configured.

The object that zoneinfo.TZPATH points to may change in response to a call to reset_tzpath(), so it is recommended to use zoneinfo.TZPATH rather than importing TZPATH from zoneinfo or assigning a long-lived variable to zoneinfo.TZPATH.

For more information on configuring the time zone search path, see Configuring the data sources.

## Exceptions and warnings   exception zoneinfo.ZoneInfoNotFoundError

Raised when construction of a ZoneInfo object fails because the specified key could not be found on the system. This is a subclass of [KeyError](https://docs.python.org/3/builtins/exceptions.html#KeyError).    exception zoneinfo.InvalidTZPathWarning

Raised when PYTHONTZPATH contains an invalid component that will be filtered out, such as a relative path.
