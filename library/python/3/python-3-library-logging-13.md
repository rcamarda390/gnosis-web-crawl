---
title: "logging — Logging facility for Python: LogRecord attributes (cont. 2)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/logging.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use logging — Logging facility for Python: LogRecord attributes (cont. 2)."
relates_to:
  - by-subject/python/3/python-3-library-logging.md
  - by-subject/python/3/python-3-library-logging-12.md
  - by-subject/python/3/python-3-library-logging-14.md
---

# logging — Logging facility for Python

> Source: https://docs.python.org/3/library/logging.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use logging — Logging facility for Python: LogRecord attributes (cont. 2).

## LogRecord attributes (cont. 2)

|  Attribute name |   Format |   Description |
|  args |   You shouldn’t need to format this yourself. |   The tuple of arguments merged into msg to produce message, or a dict whose values are used for the merge (when there is only one argument, and it is a dictionary). |
|  msg |   You shouldn’t need to format this yourself. |   The format string passed in the original logging call. Merged with args to produce message, or an arbitrary object (see [Using arbitrary objects as messages](https://docs.python.org/3/howto/logging.html#arbitrary-object-messages)). |
|  name |   %(name)s |   Name of the logger used to log the call. |
|  pathname |   %(pathname)s |   Full pathname of the source file where the logging call was issued (if available). |
|  process |   %(process)d |   Process ID (if available). |
|  processName |   %(processName)s |   Process name (if available). |
|  relativeCreated |   %(relativeCreated)d |   Time in milliseconds when the LogRecord was created, relative to the time the logging module was loaded. |
|  stack_info |   You shouldn’t need to format this yourself. |   Stack frame information (where available) from the bottom of the stack in the current thread, up to and including the stack frame of the logging call which resulted in the creation of this record. |
|  thread |   %(thread)d |   Thread ID (if available). |
|  threadName |   %(threadName)s |   Thread name (if available). |
|  taskName |   %(taskName)s |   [asyncio.Task](https://docs.python.org/3/library/asyncio-task.html#asyncio.Task) name (if available). |

Changed in version 3.1: processName was added.

Changed in version 3.12: taskName was added.

## LoggerAdapter Objects

LoggerAdapter instances are used to conveniently pass contextual information into logging calls. For a usage example, see the section on [adding contextual information to your logging output](https://docs.python.org/3/howto/logging-cookbook.html#context-info).   class logging.LoggerAdapter(logger, extra=None, merge_extra=False)

Returns an instance of LoggerAdapter initialized with an underlying Logger instance, an optional dict-like object (extra), and an optional boolean (merge_extra) indicating whether or not the extra argument of individual log calls should be merged with the LoggerAdapter extra. The default behavior is to ignore the extra argument of individual log calls and only use the one of the LoggerAdapter instance   process(msg, kwargs)

Modifies the message and/or keyword arguments passed to a logging call in order to insert contextual information. This implementation takes the object passed as extra to the constructor and adds it to kwargs using key ‘extra’. The return value is a (msg, kwargs) tuple which has the (possibly modified) versions of the arguments passed in.    manager

Delegates to the underlying manager on logger.    _log

Delegates to the underlying _log() method on logger.

In addition to the above, LoggerAdapter supports the following methods of Logger: debug(), info(), warning(), error(), exception(), critical(), log(), isEnabledFor(), getEffectiveLevel(), setLevel() and hasHandlers(). These methods have the same signatures as their counterparts in Logger, so you can use the two types of instances interchangeably.

## LoggerAdapter Objects (cont. 1)

Changed in version 3.2: The isEnabledFor(), getEffectiveLevel(), setLevel() and hasHandlers() methods were added to LoggerAdapter. These methods delegate to the underlying logger.

Changed in version 3.6: Attribute manager and method _log() were added, which delegate to the underlying logger and allow adapters to be nested.

Changed in version 3.10: The extra argument is now optional.

Changed in version 3.13: The merge_extra parameter was added.
