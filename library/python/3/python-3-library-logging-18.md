---
title: "logging — Logging facility for Python: Module-Level Functions (cont. 7)"
category: 3
audience: agent
tags: ["python"]
source_url: https://docs.python.org/3/library/logging.html
last_reviewed: 2026-11-25
verified_against: "docs.python.org 3 3.15.2 2026-11-25"
task: "Use logging — Logging facility for Python: Module-Level Functions (cont. 7)."
relates_to:
  - by-subject/python/3/python-3-library-logging.md
  - by-subject/python/3/python-3-library-logging-17.md
  - by-subject/python/3/python-3-library-logging-19.md
---

# logging — Logging facility for Python

> Source: https://docs.python.org/3/library/logging.html · Verified against: docs.python.org 3 3.15.2 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use logging — Logging facility for Python: Module-Level Functions (cont. 7).

## Module-Level Functions (cont. 7)

When the logging module is imported, it registers this function as an exit handler (see [atexit](https://docs.python.org/3/library/atexit.html#module-atexit)), so normally there’s no need to do that manually.    logging.setLoggerClass(klass)

Tells the logging system to use the class klass when instantiating a logger. The class should define __init__() such that only a name argument is required, and the __init__() should call Logger.__init__(). This function is typically called before any loggers are instantiated by applications which need to use custom logger behavior. After this call, as at any other time, do not instantiate loggers directly using the subclass: continue to use the logging.getLogger() API to get your loggers.    logging.setLogRecordFactory(factory)

Set a callable which is used to create a LogRecord.  Parameters:

factory – The factory callable to be used to instantiate a log record.

Added in version 3.2: This function has been provided, along with getLogRecordFactory(), to allow developers more control over how the LogRecord representing a logging event is constructed.

The factory has the following signature:

factory(name, level, fn, lno, msg, args, exc_info, func=None, sinfo=None, **kwargs)

 name:

The logger name.  level:

The logging level (numeric).  fn:

The full pathname of the file where the logging call was made.  lno:

The line number in the file where the logging call was made.  msg:

The logging message.  args:

The arguments for the logging message.  exc_info:

An exception tuple, or None.  func:

The name of the function or method which invoked the logging call.  sinfo:

A stack traceback such as is provided by [traceback.print_stack()](https://docs.python.org/3/library/traceback.html#traceback.print_stack), showing the call hierarchy.  kwargs:

Additional keyword arguments.

## Module-Level Attributes   logging.lastResort

A “handler of last resort” is available through this attribute. This is a [StreamHandler](https://docs.python.org/3/library/logging.handlers.html#logging.StreamHandler) writing to sys.stderr with a level of WARNING, and is used to handle logging events in the absence of any logging configuration. The end result is to just print the message to sys.stderr. This replaces the earlier error message saying that “no handlers could be found for logger XYZ”. If you need the earlier behaviour for some reason, lastResort can be set to None.

Added in version 3.2.     logging.raiseExceptions

Used to see if exceptions during handling should be propagated.

Default: True.

If raiseExceptions is False, exceptions get silently ignored. This is what is mostly wanted for a logging system - most users will not care about errors in the logging system, they are more interested in application errors.
