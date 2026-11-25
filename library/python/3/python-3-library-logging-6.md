---
title: "logging — Logging facility for Python: Logging Levels"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/logging.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use logging — Logging facility for Python: Logging Levels."
relates_to:
  - by-subject/python/3/python-3-library-logging.md
  - by-subject/python/3/python-3-library-logging-5.md
  - by-subject/python/3/python-3-library-logging-7.md
---

# logging — Logging facility for Python

> Source: https://docs.python.org/3/library/logging.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use logging — Logging facility for Python: Logging Levels.

## Logging Levels

The numeric values of logging levels are given in the following table. These are primarily of interest if you want to define your own levels, and need them to have specific values relative to the predefined levels. If you define a level with the same numeric value, it overwrites the predefined value; the predefined name is lost.

|  Level |   Numeric value |   What it means / When to use it |
|   logging.NOTSET   |   0 |   When set on a logger, indicates that ancestor loggers are to be consulted to determine the effective level. If that still resolves to NOTSET, then all events are logged. When set on a handler, all events are handled. |
|   logging.DEBUG   |   10 |   Detailed information, typically only of interest to a developer trying to diagnose a problem. |
|   logging.INFO   |   20 |   Confirmation that things are working as expected. |
|   logging.WARNING   |   30 |   An indication that something unexpected happened, or that a problem might occur in the near future (e.g. ‘disk space low’). The software is still working as expected. |
|   logging.ERROR   |   40 |   Due to a more serious problem, the software has not been able to perform some function. |
|   logging.CRITICAL   |   50 |   A serious error, indicating that the program itself may be unable to continue running. |

## Handler Objects

Handlers have the following attributes and methods. Note that Handler is never instantiated directly; this class acts as a base for more useful subclasses. However, the __init__() method in subclasses needs to call Handler.__init__().   class logging.Handler   __init__(level=NOTSET)

Initializes the Handler instance by setting its level, setting the list of filters to the empty list and creating a lock (using createLock()) for serializing access to an I/O mechanism.    createLock()

Initializes a thread lock which can be used to serialize access to underlying I/O functionality which may not be threadsafe.    acquire()

Acquires the thread lock created with createLock().    release()

Releases the thread lock acquired with acquire().    setLevel(level)

Sets the threshold for this handler to level. Logging messages which are less severe than level will be ignored. When a handler is created, the level is set to NOTSET (which causes all messages to be processed).

See Logging Levels for a list of levels.

Changed in version 3.2: The level parameter now accepts a string representation of the level such as ‘INFO’ as an alternative to the integer constants such as INFO.     setFormatter(fmt)

Sets the formatter for this handler to fmt. The fmt argument must be a Formatter instance or None.    addFilter(filter)

Adds the specified filter filter to this handler.    removeFilter(filter)

Removes the specified filter filter from this handler.    filter(record)

Apply this handler’s filters to the record and return True if the record is to be processed. The filters are consulted in turn, until one of them returns a false value. If none of them return a false value, the record will be emitted. If one returns a false value, the handler will not emit the record.    flush()
