---
title: "zoneinfo — IANA time zone support: Configuring the data sources"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/zoneinfo.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.0 2026-10-12"
task: "Use zoneinfo — IANA time zone support: Configuring the data sources."
relates_to:
  - by-subject/python/3/python-3-library-zoneinfo.md
  - by-subject/python/3/python-3-library-zoneinfo-3.md
---

# zoneinfo — IANA time zone support

> Source: https://docs.python.org/3/library/zoneinfo.html · Verified against: docs.python.org 3 3.15.0 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use zoneinfo — IANA time zone support: Configuring the data sources.

## Configuring the data sources

When ZoneInfo(key) is called, the constructor first searches the directories specified in TZPATH for a file matching key, and on failure looks for a match in the tzdata package. This behavior can be configured in three ways:
1. The default TZPATH when not otherwise specified can be configured at compile time.
1. TZPATH can be configured using an environment variable.
1. At runtime, the search path can be manipulated using the reset_tzpath() function.

#### Compile-time configuration

The default TZPATH includes several common deployment locations for the time zone database (except on Windows, where there are no “well-known” locations for time zone data). On POSIX systems, downstream distributors and those building Python from source who know where their system time zone data is deployed may change the default time zone path by specifying the compile-time option TZPATH (or, more likely, the [configure flag --with-tzpath](https://docs.python.org/3/using/configure.html#cmdoption-with-tzpath)), which should be a string delimited by [os.pathsep](by-subject/python/3/python-3-library-os.md).

On all platforms, the configured value is available as the TZPATH key in [sysconfig.get_config_var()](https://docs.python.org/3/library/sysconfig.html#sysconfig.get_config_var).

#### Environment configuration

When initializing TZPATH (either at import time or whenever reset_tzpath() is called with no arguments), the zoneinfo module will use the environment variable PYTHONTZPATH, if it exists, to set the search path.   PYTHONTZPATH

## Configuring the data sources (cont. 1)

This is an [os.pathsep](by-subject/python/3/python-3-library-os.md)-separated string containing the time zone search path to use. It must consist of only absolute rather than relative paths. Relative components specified in PYTHONTZPATH will not be used, but otherwise the behavior when a relative path is specified is implementation-defined; CPython will raise InvalidTZPathWarning, but other implementations are free to silently ignore the erroneous component or raise an exception.

To set the system to ignore the system data and use the tzdata package instead, set PYTHONTZPATH="".

#### Runtime configuration

The TZ search path can also be configured at runtime using the reset_tzpath() function. This is generally not an advisable operation, though it is reasonable to use it in test functions that require the use of a specific time zone path (or require disabling access to the system time zones).
